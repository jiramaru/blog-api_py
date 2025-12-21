from fastapi import HTTPException
import status


class APIException(HTTPException):
    def __init__(
        self,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail: str = "Internal Server Error",
        headers: dict = None,
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)


class NotFoundException(APIException):
    def __init__(self, detail: str = "Resource Not Found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
