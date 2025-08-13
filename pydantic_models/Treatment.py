from pydantic import BaseModel, Field, validator, root_validator
from datetime import date
from pydantic.typing import Literal, Optional

class Treatment(BaseModel):
    """
    Data Model definition for Treatment Entity

    """

    donor_id: str = Field(
        description="Foreign key to map donor ID", 
        examples="DO-31724")
    
    treatment_id: str = Field(
        description="Primary key for this treatment", 
        examples="TR-7391493")
    
    event_id: str = Field(
        description="Foreign key to map a patient to the event", 
        examples="EV-20201123")
    
    treatment_name: str = Field(
        description="Name of the treatment given to the samples i.e. name of the chemical/drug/therapy", 
        examples="Carboplatin")
    
    treatment_response: Optional[Literal[
    'Complete remission',
    'Complete remission with incomplete hematologic recovery (cri)',
    'Complete remission without minimal residual disease (crmrd-)',
    'Hematologic relapse (after crmrd-, cr, cri)',
    'Molecular relapse (after crmrd-)',
    'Partial remission',
    'Progressive disease',
    'Stable disease',
    'Cytogenetic complete remission (crc)',
    'Molecular complete remission (crm)',
    'Morphologic complete remission',
    'Morphologic complete remission with incomplete blood count recovery (cri)',
    'Morphologic leukemia-free state',
    'Immune complete response (icr)',
    'Immune confirmed progressive disease (icpd)',
    'Immune partial response (ipr)',
    'Immune stable disease (isd)',
    'Immune unconfirmed progressive disease (iupd)',
    'No evidence of disease (ned)',
    'Minor response',
    'Physician assessed complete response',
    'Physician assessed partial response',
    'Physician assessed progressive disease',
    'Physician assessed stable disease'
    ]] = Field(
            description="This field indicates the type/extent of response to the treatment", 
            examples="Partial Response"
        )
    
    treatment_response_criteria_method: Optional[Literal[
        'eln dohner aml 2017 oncology response criteria',
        'iwg cheson aml 2003 oncology response criteria',
        'irecist',
        'recist',
        'response assessment in neuro-oncology (rano)',
        'physician assessed response criteria'
        ]] = Field(
            description="This field indicates the criteria used to document response to the treatment"
        )
    
    treatment_type: Literal['Medication','Chemotherapy', 'Radiation Therapy', 'Surgery', 'Cognitive behavioral therapy'] = Field(
        description="Medication,Chemotherapy,Radiation Therapy,Surgery on Primary Tumor, Surgery on Lymph Node, cognitive behavioral therapy", 
        examples="Chemotherapy")
    
    treatment_type_detail: Literal['Biopsy', 'Resection, 3D conformal', 'Intensity-modulated radiation therapy', 'Volumetric modulated radiation therapy', 'Image-guided radiation therapy', 'Stereotactic radiosurgery', 'Brachytherapy',' Superficial x-ray radiation therapy', 'Intraoperative radiation therapy', 'Other', 'Unknown'] = Field(
        description="Treatment details which capture type of surgery, types of radiotherapy",
        examples="Biopsy")

    treatment_dosage: float = Field(
        description="Treatment dosage for the drug administered over a defined period. Dosages can be increase or decreased as disease/condition improves or degrades", 
        examples="100",
        ge=0)
    
    treatment_anatomic_site: str = Field(
        description="Anatomical site of administered drug or chemotherapy",
        examples="arm"
    )

    treatment_anatomical_site_type: Literal["Primary Tumor", "Lymph Node", "Metastatic"] = Field(
        description="Anatomical site type such as primary, lymph node or metastatic",
        examples="Metastatic"
    )

    days_per_cycle_of_chemotherapy: Optional[int] = Field(
        description="Days per cycle of chemotherapy",
    )

    number_of_cycles_of_chemotherapy: Optional[int] = Field(
        description="The number of cycles of chemotherapy refers to the repeated administration of chemotherapy drugs over a defined period",
        examples="4",
        ge=1
    )

    route_of_administration: Optional[Literal["Oral", "Intravenous", "Subcutaneous"]] = Field(
        description="The route of administration describes how chemotherapy drugs are delivered into the body",
        examples="Intravenous"
    )

    adverse_event_list: Optional[list] = Field(
        description="Adverse events refer to undesirable or harmful effects experienced by patients as a result of chemotherapy or drug treatments",
        examples="['Nausea', 'Headache']"
    )

    adverse_event_treatment: Optional[str] = Field(
        description="Adverse event treatment involves managing and mitigating the side effects and complications associated with drug or chemotherapy",
        examples="Zofran"
    )

    location_reaction_reported: Optional[str] = Field(
        description="Location of Adverse Event",
        examples="injection site redness"
    )

    severity_reported: Optional[Literal["Mild", "Moderate", "Severe", "Life Threatening"]] = Field(
        description="Severity of the adverse event",
        examples="Mild"
    )

    previous_treatments: Optional[str] = Field(
        description="Previous treatments for the donor"
    )

    failed_treatments: Optional[str] = Field(
        description="Failed treatments of the donor"
    )

    treatment_switch: Optional[str] = Field(
        description="Treatment switch information for the donor"
    )

    drug_class: Optional[str] = Field(
        description="The class that drug belongs to in ATC Classification"
    )

    drug_brand_name: Optional[str] = Field(
        description="The brand name of the drug in use"
    )

    drug_name_generic: Optional[str] = Field(
        description="",
        example="Diazepam"
    )

    treatment_chronology_with_surgery: Optional[str] = Field(
        description="The order of events for treatment and surgery"
    )

    treatment_start_date: Optional[date] = Field(
        description="Start date for treatment"
    )

    treatment_end_date: Optional[date] = Field(
        description="End date for treatment"
    )

    is_treatment_ongoing: Optional[bool] = Field(
        description="If the patient is currently undergoing treatment or not"
    )

    is_primary_treatment: Optional[bool] = Field(
        description="Is the treatment type received primary or not"
    )

    line_of_treatment: Optional[str] = Field(
        description="If not primary, what is the line of treatment?"
    )

    response_to_treatment_criteria_method: Optional[str] = Field(
        description="Indicate the criteria used to assess the donor's response to the applied treatment regimen"
    )

    outcome_of_treatment: Optional[str] = Field(
        description="Indicate the donor's outcome of the prescribed treatment"
    )

    toxicity_type: Optional[str] = Field(
        description="If the treatment was terminated early due to acute toxicity, indicate whether it was due to hematological toxicity or non-hematological toxicity"
    )

    hematological_toxicity: Optional[str] = Field(
        description="Indicate the hematological toxicities which caused early termination of the treatment"
    )

    non_hematological_toxicity: Optional[str] = Field(
        description="Indicate the non-hematological toxicities which caused early termination of the treatment"
    )

    @root_validator
    def check_treatment_response(cls, values):
        method = values.get('treatment_response_criteria_method')
        response = values.get('treatment_response')

        if method and response:
            if method == 'eln dohner aml 2017 oncology response criteria':
                checkList = [
                    'Complete remission',
                    'Complete remission with incomplete hematologic recovery (CRI)',
                    'Complete remission without minimal residual disease (CRMRD-)',
                    'Hematologic relapse (after CRMRD-, CR, CRI)',
                    'Molecular relapse (after CRMRD-)',
                    'Partial remission',
                    'Progressive disease',
                    'Stable disease'
                ]
            elif method == 'iwg cheson aml 2003 oncology response criteria':
                checkList = [
                    'Cytogenetic complete remission (CRC)',
                    'Molecular complete remission (CRM)',
                    'Morphologic complete remission',
                    'Morphologic complete remission with incomplete blood count recovery (CRI)',
                    'Morphologic leukemia-free state',
                    'Partial remission'
                ]
            elif method == 'irecist':
                checkList = [
                    'Immune complete response (ICR)',
                    'Immune confirmed progressive disease (ICPD)',
                    'Immune partial response (IPR)',
                    'Immune stable disease (ISD)',
                    'Immune unconfirmed progressive disease (IUPD)'
                ]
            elif method == 'recist':
                checkList = [
                    'Complete response',
                    'No evidence of disease (NED)',
                    'Partial response',
                    'Progressive disease',
                    'Stable disease'
                ]
            elif method == 'response assessment in neuro-oncology (rano)':
                checkList = [
                    'Complete response',
                    'Minor response',
                    'Partial response',
                    'Progressive disease',
                    'Stable disease'
                ]
            elif method == 'physician assessed response criteria':
                checkList = [
                    'Physician assessed complete response',
                    'Physician assessed partial response',
                    'Physician assessed progressive disease',
                    'Physician assessed stable disease'
                ]
            else:
                raise ValueError(f'Invalid treatment response criteria method: {method}')

            if response not in checkList:
                raise ValueError(f'Treatment response "{response}" does not match any criteria for the chosen method: {method}')
        
        return values

    @validator('treatment_end_date')
    def end_date_must_be_after_start_date(cls, v, values, **kwargs):
        if 'treatment_start_date' in values and v and values['treatment_start_date'] and v < values['treatment_start_date']:
            raise ValueError('treatment_end_date must be after treatment_start_date')
        return v
    
    @root_validator
    def check_chemotherapy_attributes(cls, values):
        treatment_type = values.get('treatment_type')
        days_per_cycle = values.get('days_per_cycle_of_chemotherapy')
        num_cycles = values.get('number_of_cycles_of_chemotherapy')
        route_of_admin = values.get('route_of_administration')

        if treatment_type == 'Chemotherapy':
            if days_per_cycle is None:
                raise ValueError('days_per_cycle_of_chemotherapy must be provided for Chemotherapy treatments')
            if num_cycles is None:
                raise ValueError('number_of_cycles_of_chemotherapy must be provided for Chemotherapy treatments')
            if route_of_admin is None:
                raise ValueError('route_of_administration must be provided for Chemotherapy treatments')
        
        return values

    @root_validator(pre=True)
    def check_treatment_type(cls, values):
        treatment_type = values.get('treatment_type')
        if treatment_type is None or treatment_type == 'Unknown':
            raise ValueError('treatmentType cannot be None or Unknown when adding values to all fields')
        return values
    
    @root_validator
    def check_missing_treatment_id(cls, values):
        treatment_id = values.get('treatment_id')
        if not treatment_id:
            raise ValueError('treatment_id is required')
        return values

    @validator('treatment_dosage')
    def validate_treatment_dosage(cls, value):
        if value < 0:
            raise ValueError('treatment_dosage must be greater than or equal to 0')
        return value

    @root_validator
    def check_dates(cls, values):
        start_date = values.get('treatment_start_date')
        end_date = values.get('treatment_end_date')
        if start_date and end_date and end_date < start_date:
            raise ValueError('treatment_end_date must be after treatment_start_date')
        return values

    @validator('treatment_type')
    def validate_treatment_type(cls, value):
        if value == 'Unknown':
            raise ValueError('treatment_type cannot be Unknown')
        return value

    @root_validator
    def check_primary_treatment(cls, values):
        is_primary = values.get('is_primary_treatment')
        line_of_treatment = values.get('line_of_treatment')
        if is_primary and line_of_treatment:
            raise ValueError('line_of_treatment should not be set if is_primary_treatment is True')
        if not is_primary and not line_of_treatment:
            raise ValueError('line_of_treatment should be set if is_primary_treatment is False')
        return values

    @root_validator
    def validate_route_of_administration(cls, values):
        treatment_type = values.get('treatment_type')
        route_of_administration = values.get('route_of_administration')
        if treatment_type != 'Chemotherapy' and route_of_administration:
            raise ValueError('route_of_administration is not applicable for non-chemotherapy treatments')
        return values