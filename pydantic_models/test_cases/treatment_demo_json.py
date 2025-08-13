valid_data = {
    "donor_id": "DO-31724",
    "treatment_id": "TR-7391493",
    "event_id": "EV-20201123",
    "treatment_name": "Carboplatin",
    "treatment_response": "Partial response",
    "treatment_response_criteria_method": "recist",
    "treatment_type": "Chemotherapy",
    "treatment_type_detail": "Biopsy",
    "treatment_dosage": 100.0,
    "treatment_anatomic_site": "arm",
    "treatment_anatomical_site_type": "Metastatic",
    "days_per_cycle_of_chemotherapy": 21,
    "number_of_cycles_of_chemotherapy": 4,
    "route_of_administration": "Intravenous",
    "adverse_event_list": ["Nausea"],
    "adverse_event_treatment": "Zofran",
    "location_reaction_reported": "injection site redness",
    "severity_reported": "Mild",
    "previous_treatments": "Chemotherapy, Radiation Therapy",
    "failed_treatments": "Radiation Therapy",
    "treatment_switch": "Switched from Radiation to Chemotherapy",
    "drug_class": "Antineoplastic",
    "drug_brand_name": "Paraplatin",
    "drug_name_generic": "Carboplatin",
    "treatment_chronology_with_surgery": "Surgery before Chemotherapy",
    "treatment_start_date": "2020-11-01",
    "treatment_end_date": "2020-12-01",
    "is_treatment_ongoing": False,
    "is_primary_treatment": True,
    "line_of_treatment": None,
    "response_to_treatment_criteria_method": "recist",
    "outcome_of_treatment": "Stable Disease",
    "toxicity_type": "Non-Hematological",
    "hematological_toxicity": None,
    "non_hematological_toxicity": "Nausea"
}


invalid_dataset = {
    "donor_id": "DO-31724",  # valid
    # "treatment_id": "TR-7391493",  # Test Case 2: Missing Required Field (commented out to make it invalid)
    "event_id": "EV-20201123",  # valid
    "treatment_name": "Carboplatin",  # valid
    "treatment_response": "Complete remission",  # valid
    "treatment_response_criteria_method": "iwg cheson aml 2003 oncology response criteria",
    "treatment_type": "Chemotherapy",  # valid
    "treatment_type_detail": "Biopsy",  # valid
    "treatment_dosage": -50.0,  # Test Case 3: Invalid Treatment Dosage
    "treatment_anatomic_site": "arm",  # valid
    "treatment_anatomical_site_type": "Metastatic",  # valid
    "days_per_cycle_of_chemotherapy": None,  # Test Case 6: Invalid Chemotherapy Attributes
    "number_of_cycles_of_chemotherapy": None,  # Test Case 6: Invalid Chemotherapy Attributes
    "route_of_administration": "Intravenous",  # valid
    "adverse_event_list": ["Nausea"],  # valid
    "adverse_event_treatment": "Zofran",  # valid
    "location_reaction_reported": "injection site redness",  # valid
    "severity_reported": None,  # Test Case 9: Severity Reported as None
    "previous_treatments": "Chemotherapy, Radiation Therapy",  # valid
    "failed_treatments": "Radiation Therapy",  # valid
    "treatment_switch": "Switched from Radiation to Chemotherapy",  # valid
    "drug_class": "Antineoplastic",  # valid
    "drug_brand_name": "Paraplatin",  # valid
    "drug_name_generic": "Carboplatin",  # valid
    "treatment_chronology_with_surgery": "Surgery before Chemotherapy",  # valid
    "treatment_start_date": "2020-12-01",  # Test Case 4: End Date Before Start Date
    "treatment_end_date": "2020-11-01",  # Test Case 4: End Date Before Start Date
    "is_treatment_ongoing": False,  # valid
    "is_primary_treatment": True,  # Test Case 7: Primary Treatment with Line of Treatment
    "line_of_treatment": "Second Line",  # Test Case 7: Primary Treatment with Line of Treatment
    "response_to_treatment_criteria_method": "recist",  # valid
    "outcome_of_treatment": "Stable Disease",  # valid
    "toxicity_type": "Non-Hematological",  # valid
    "hematological_toxicity": None,  # valid
    "non_hematological_toxicity": "Nausea"  # valid
}

# Test Case 5: Unknown Treatment Type
invalid_dataset_5 = invalid_dataset.copy()
invalid_dataset_5['treatment_type'] = 'Unknown'

# Test Case 8: Non-Primary Treatment with Invalid Line of Treatment
invalid_dataset_8 = invalid_dataset.copy()
invalid_dataset_8['is_primary_treatment'] = False
invalid_dataset_8['line_of_treatment'] = "First Line"

# Test Case 11: Route of Administration for Non-Chemotherapy Treatment
invalid_dataset_11 = invalid_dataset.copy()
invalid_dataset_11['treatment_type'] = 'Radiation Therapy'
invalid_dataset_11['route_of_administration'] = 'Oral'
