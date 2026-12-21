# AirBnB Clone

## Description

The AirBnB Clone is a simplified implementation of the AirBnB application. The project aims to develop a command-line interface that allows users to create, retrieve, update, and delete objects.

The project introduces object-oriented programming, data serialization, JSON file storage, and unit testing in Python.

## Command Interpreter

The command interpreter is a command-line program that allows users to manage objects in the application.

### How to start it

Clone the project repository and navigate to the project directory.

Run:

```bash
./console.py
```

### How to use it

Once the command interpreter starts, the `(hbnb)` prompt appears. You can enter commands to manage objects.

### Available commands

- `help` – Displays available commands.
- `quit` – Exits the command interpreter.
- `create` – Creates a new object.
- `show` – Displays an object.
- `all` – Displays all objects.
- `update` – Updates an object's attributes.
- `destroy` – Deletes an object.

### Examples

```bash
(hbnb) create User
(hbnb) all User
(hbnb) show User <object_id>
(hbnb) update User <object_id> name "Grace"
(hbnb) destroy User <object_id>
(hbnb) quit
```

## Authors

See the AUTHORS file for the list of project contributors.
