from unittest.mock import MagicMock, patch

from botocore.exceptions import ClientError

from app.storage.minio_client import MinioClient


@patch("boto3.client")
def test_minio_client_health_check_failure(mock_boto3: MagicMock) -> None:
    mock_s3 = MagicMock()
    error_response = {'Error': {'Code': '500', 'Message': 'Error'}}
    mock_s3.head_bucket.side_effect = ClientError(error_response, 'operation_name')
    mock_boto3.return_value = mock_s3
    
    client = MinioClient()
    assert client.check_health() is False

@patch("boto3.client")
def test_minio_client_get_item_not_found(mock_boto3: MagicMock) -> None:
    mock_s3 = MagicMock()
    error_response = {'Error': {'Code': 'NoSuchKey', 'Message': 'Not Found'}}
    mock_s3.get_object.side_effect = ClientError(error_response, 'operation_name')
    mock_boto3.return_value = mock_s3
    
    client = MinioClient()
    assert client.get_item("missing-id") is None
