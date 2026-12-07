from fastapi.responses import JSONResponse

DEFAULT_RESPONSE = {
  "error": None,
  "data": None
}

# Custom response function to standardize API responses
def custom_response(data, error=None, status=200, is_swagger=False):
  res_data = data['data'] if data and 'data' in data else data
  
  return JSONResponse(
    status_code=status,
    content={ "error": error, "data": res_data }
) if not is_swagger else { "error": error, "data": res_data }