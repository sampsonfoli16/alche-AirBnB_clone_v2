#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""

from datetime import datetime
from fabric.api import env, local, put, run
import os

env.hosts = ['16.60.165.201', '13.40.6.196']


def do_pack():
    """Create a compressed .tgz archive of the web_static directory.

    Returns:
        str: Path to the generated archive, or None on failure.
    """
    if not os.path.isdir("versions"):
        os.makedirs("versions")

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(timestamp)

    print("Packing web_static to {}".format(archive_path))
    result = local("tar -cvzf {} web_static".format(archive_path))
    if result.failed:
        return None

    size = os.path.getsize(archive_path)
    print("web_static packed: {} -> {}Bytes".format(archive_path, size))
    return archive_path


def do_deploy(archive_path):
    """Distribute and deploy an archive to the web servers.

    Args:
        archive_path (str): Local path to the .tgz archive.

    Returns:
        bool: True if all operations succeeded, False otherwise.
    """
    if not os.path.exists(archive_path):
        return False

    try:
        filename = os.path.basename(archive_path)
        name = os.path.splitext(filename)[0]
        release_dir = "/data/web_static/releases/{}/".format(name)

        put(archive_path, "/tmp/{}".format(filename))
        run("mkdir -p {}".format(release_dir))
        run("tar -xzf /tmp/{} -C {}".format(filename, release_dir))
        run("rm /tmp/{}".format(filename))
        run("if [ -d {0}web_static ]; then "
            "mv {0}web_static/* {0} 2>/dev/null || true; "
            "rm -rf {0}web_static; fi".format(release_dir))
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_dir))
        print("New version deployed!")
        return True
    except Exception:
        return False


def deploy():
    """Create and distribute an archive to the web servers.

    Returns:
        bool: True if deployment succeeded, False otherwise.
    """
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
