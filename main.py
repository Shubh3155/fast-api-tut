from fastapi import FastAPI, Path, HTTPException, Query
import json
app = FastAPI()

def load_patients():
    with open('patients.json', 'r') as f:
        return json.load(f)

@app.get("/")
def hello():
    return {'message': 'Patient Management System API'}

@app.get('/about')
def about():
    return {'message' : 'Fully Functional API for managing patient data, including CRUD operations and data validation.'}

@app.get('/view')
def view():
    return load_patients()

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P001")):
    patients = load_patients()
    if patient_id in patients:
        return patients[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description="The field to sort patients by (e.g., 'age', 'name')"), order: str = Query('asc', description="Sort order: 'asc' for ascending, 'desc' for descending")):
    valid_fields = ['age', 'name', 'city', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid fields are: {valid_fields}")
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid sort order. Use 'asc' or 'desc'.")
    
    data = load_patients()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by), reverse=sort_order)
    return sorted_data