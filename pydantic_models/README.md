# Pydantic Model README

## Overview

This repository contains Pydantic models for representing structured data in Python applications. Pydantic is a data validation and settings management library, which makes it easy to define and validate data models with Python type annotations.

## Features

- **Data Validation**: Pydantic automatically validates data against the defined model, ensuring it conforms to the specified structure and constraints.
- **Type Hinting**: Model fields are defined using Python type annotations, providing clear documentation and enabling type checking.
- **Settings Management**: Pydantic models can also be used for managing application settings, allowing for easy loading and validation of configuration files.
- **JSON Serialization**: Pydantic models can be easily serialized to and deserialized from JSON, making them compatible with various data interchange formats.

## Getting Started

To use the Pydantic models in this repository, follow these steps:

1. **Installation**: Install the Pydantic library using pip:

   ```bash
   pip install pydantic

2. **Model Definition**: Define your data model by subclassing the `pydantic.BaseModel` class and specifying fields with type annotations.

   ```python
   from pydantic import BaseModel

   class MyModel(BaseModel):
       donor_id: str
       treatment_id: str

3. **Data Validation**: Use the defined model to validate data instances. Pydantic will automatically validate the data against the model schema.

   ```bash
   python3 validator.py 

4. **Accessing Data**: Access validated data using attribute access or dictionary syntax.

   ```python
   print(my_instance.donor_id)
   print(my_instance.treatment_id)

5. **Serialization**: Serialize model instances to JSON and deserialize JSON data to model instances.

   ```python
   json_data = my_instance.json()
   print(json_data)

   new_instance = MyModel.parse_raw(json_data)
