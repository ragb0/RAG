from enum import Enum

class ResponseSignal(Enum):

       FILE_VALIDATED_SUCCESSFULLY = "File validated successfully"
       INVALID_FILE_TYPE = "Invalid file type. Allowed types: "
       FILE_SIZE_EXCEEDED = "File size exceeds the maximum limit of "
       FILE_UPLOADED_SUCCESSFULLY = "File uploaded successfully"
       FILE_UPLOADECD_FAILED = "File upload failed"
       PROCESSING_FAILED = "File processing failed"
       PROCESSING_SUCCESSFUL = "File processed successfully"
       NO_FILE_ERROR = "not_found_file"
       FILE_ID_ERROR = "no_file_found_with_this_id"

