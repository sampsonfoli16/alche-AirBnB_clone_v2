#!/usr/bin/python3
"""Command interpreter for the AirBnB clone project."""
import cmd
from models import storage
from models.amenity import Amenity
from models.base_model import BaseModel
from models.city import City
from models.place import Place
from models.review import Review
from models.state import State
from models.user import User


class HBNBCommand(cmd.Cmd):
    """Command interpreter class for managing AirBnB objects."""

    prompt = "(hbnb) "
    classes = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program."""
        print()
        return True

    def emptyline(self):
        """Do nothing on empty input line."""
        pass

    @staticmethod
    def _parse_params(params):
        """Parse key=value parameters into a dictionary of typed values."""
        attrs = {}
        for param in params:
            if "=" not in param:
                continue
            key, val = param.split("=", 1)
            if not key:
                continue
            if len(val) >= 2 and val.startswith('"') and val.endswith('"'):
                attrs[key] = val[1:-1].replace('\\"', '"').replace("_", " ")
            elif "." in val:
                try:
                    attrs[key] = float(val)
                except ValueError:
                    continue
            else:
                try:
                    attrs[key] = int(val)
                except ValueError:
                    continue
        return attrs

    def do_create(self, arg):
        """Create a new instance of a class, save it, and print its id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        attrs = self._parse_params(args[1:])
        obj = HBNBCommand.classes[cls_name](**attrs)
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Print the string representation of an instance."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        print(obj)

    def do_destroy(self, arg):
        """Delete an instance based on class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        obj.delete()
        storage.save()

    def do_all(self, arg):
        """Print string representations of all instances or of a class."""
        args = arg.split()
        if args:
            if args[0] not in HBNBCommand.classes:
                print("** class doesn't exist **")
                return
            objs = storage.all(HBNBCommand.classes[args[0]]).values()
        else:
            objs = storage.all().values()
        print([str(obj) for obj in objs])

    def do_update(self, arg):
        """Update an instance attribute based on class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        attr_name = args[2]
        raw_val = args[3].strip('"')
        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            try:
                raw_val = attr_type(raw_val)
            except (ValueError, TypeError):
                pass
        setattr(obj, attr_name, raw_val)
        obj.save()


if __name__ == "__main__":
    HBNBCommand().cmdloop()
