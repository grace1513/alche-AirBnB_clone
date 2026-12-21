
#!/usr/bin/python3
"""Defines the FileStorage class."""

import json


class FileStorage:
    """Serializes instances to a JSON file and deserializes them."""

    __file_path = "file.json"
    __objects = {}

    __classes = {
        "BaseModel": "models.base_model",
        "User": "models.user",
        "Place": "models.place",
        "State": "models.state",
        "City": "models.city",
        "Amenity": "models.amenity",
        "Review": "models.review"
    }

    def all(self):
        """Return the dictionary of stored objects."""
        return self.__objects

    def new(self, obj):
        """Add an object to the storage dictionary."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        self.__objects[key] = obj

    def save(self):
        """Serialize objects and save them to a JSON file."""
        objects_dict = {}

        for key, obj in self.__objects.items():
            objects_dict[key] = obj.to_dict()

        with open(self.__file_path, "w", encoding="utf-8") as file:
            json.dump(objects_dict, file)

    def reload(self):
        """Deserialize JSON file and recreate objects."""
        try:
            with open(self.__file_path, "r", encoding="utf-8") as file:
                objects_dict = json.load(file)
        except FileNotFoundError:
            return

        for key, value in objects_dict.items():
            class_name = value.get("__class__")

            if class_name not in self.__classes:
                continue

            module_name = self.__classes[class_name]
            module = __import__(module_name, fromlist=[class_name])
            class_obj = getattr(module, class_name)

            self.__objects[key] = class_obj(**value)

    def delete(self, obj=None):
        """Delete an object from the storage dictionary."""
        if obj is None:
            return

        key = "{}.{}".format(obj.__class__.__name__, obj.id)

        if key in self.__objects:
            del self.__objects[key]

