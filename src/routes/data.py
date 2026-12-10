from fastapi import status, FastAPI, APIRouter, Depends, UploadFile
from fastapi.responses import JSONResponse
import os 
from helpers.conifg import get_settings, Settings
from controllers import DataController, ProjectController, ProcessController
import aiofiles
from models import ResponseSignal 
import logging
from .schema.data import ProcessRequest

logger = logging.getLogger("uvicorn.error")

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str,
                      file: UploadFile, 
                      app_settings: Settings = Depends(get_settings)):

    data_controller = DataController()
    # validate the file type and size
    is_valid, result_signal = data_controller.validate_uploaded_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={

                "result_signal": result_signal
                
                     }
            )
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path, file_id = data_controller.generate_unique_filepath(orig_file_name=file.filename, project_id=project_id)

    try:
        # Save the uploaded file to the project directory
        async with aiofiles.open(file_path, 'wb') as out_file:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await out_file.write(chunk)
    except Exception as e:
        logger.error(f"Error occurred while uploading file: {e}")
        return JSONResponse(
            status_code=status.status.HTTP_400_BAD_REQUEST,
            content={
                "result_signal": ResponseSignal.FILE_UPLOAD_FAILED.value
            }
        )

    return JSONResponse(
            content={
   
                   "result_signal": ResponseSignal.FILE_UPLOADED_SUCCESSFULLY.value,
                     "file_id": file_id,
                   
                        }
               )
@data_router.post("/process/{project_id}")
async def process_data(project_id: str, process_request: ProcessRequest):
        file_id= process_request.file_id
        chunk_size= process_request.chunk_size
        overlap_size= process_request.overlap_size

        process_controller = ProcessController(project_id=project_id)
        file_content = process_controller.get_file_content(file_id=file_id)
        file_chunks = process_controller.process_file_content(file_content=file_content,
                                                               file_id=file_id, 
                                                               chunk_size=chunk_size,
                                                                 overlap_size=overlap_size)
        if file_chunks is None or len(file_chunks) == 0:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={
                    "result_signal": ResponseSignal.PROCESSING_FAILED.value
                }
            )
        return file_chunks
