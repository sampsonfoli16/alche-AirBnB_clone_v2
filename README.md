# AirBnB Clone v2 - Deploy Static

This repository contains Bash and Fabric scripts for setting up web servers and deploying `web_static` archives.

## Files

- `0-setup_web_static.sh`: Configures Nginx and `/data/web_static/` directories on web servers.
- `1-pack_web_static.py`: Fabric script that packages `web_static` into a `.tgz` archive in `versions/`.
- `2-do_deploy_web_static.py`: Fabric script that distributes and deploys an archive to web servers.
- `3-deploy_web_static.py`: Fabric script that performs full packing and deployment via `deploy()`.
