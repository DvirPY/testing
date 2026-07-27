import os
class FileManager:
    def create_file(self, filename, text):
        with open(filename, "w") as file:
            file.write(text)

    def file_exists(self, filename):
        try:
            with open(filename, "r"):
                return True
        except FileNotFoundError:
            return False

    def read_file(self, filename):
        with open(filename, "r") as file:
            return file.read()

    def append_to_file(self, filename, text):
        with open(filename, "a") as file:
            file.write(text)

    def count_lines(self, filename):
        with open(filename, "r") as file:
            return len(file.readlines())

    def is_file_empty(self, filename):
        with open(filename, "r") as file:
            return file.read() == ""

    def say_hello(self):
        print("hello")