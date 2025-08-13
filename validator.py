from pydantic import ValidationError
import logging

from pydantic_models.Treatment import Treatment
from pydantic_models.test_cases.treatment_demo_json import valid_data, invalid_dataset

logger = logging.getLogger()
logging.basicConfig(level=logging.INFO)

def validate_treatment(data):
    try:
        treatment = Treatment(**data)
        logger.info("Validation passed")
        return treatment.json()
    except ValidationError as e:
        logger.warning("Validation failed")
        return str(e)

def perform_validation(test_data, test_name):
    logging.info(f"Performing validation using {test_name}")
    result = validate_treatment(test_data)
    print(result)

if __name__ == "__main__":
    perform_validation(invalid_dataset, "Test Data 1")
    perform_validation(valid_data, "Test Data 2")
