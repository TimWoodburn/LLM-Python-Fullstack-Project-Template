import json

import boto3
from botocore.exceptions import ClientError

from app.core import settings, url_translator
from app.logging import get_logger
from app.models.item import Item

log = get_logger(__name__)

class MinioClient:
    def __init__(self) -> None:
        self.endpoint = settings.MINIO_ENDPOINT
        if not self.endpoint.startswith("http"):
            self.endpoint = f"http://{self.endpoint}"

        self.bucket = settings.MINIO_BUCKET
        self.s3 = boto3.client(
            "s3",
            endpoint_url=self.endpoint,
            aws_access_key_id=settings.MINIO_ROOT_USER,
            aws_secret_access_key=settings.MINIO_ROOT_PASSWORD,
            region_name="us-east-1"
        )

    def get_presigned_url(self, item_id: str, expires_in: int = 3600) -> str:
        """
        Generates a presigned URL for an item and translates it to a public-facing URL
        that is accessible from the browser.
        """
        key = f"items/{item_id}.json"
        try:
            internal_url = self.s3.generate_presigned_url(
                "get_object",
                Params={"Bucket": self.bucket, "Key": key},
                ExpiresIn=expires_in
            )
            # Translate 'minio:9000' -> 'localhost:9000' (or whatever is in MINIO_PUBLIC_ENDPOINT)
            public_url = url_translator.to_public(internal_url)
            return public_url
        except ClientError as e:
            log.error("minio_presigned_url_failed", error=str(e), key=key)
            raise

    def check_health(self) -> bool:
        try:
            self.s3.head_bucket(Bucket=self.bucket)
            return True
        except ClientError as e:
            log.error("minio_health_check_failed", error=str(e), bucket=self.bucket)
            return False

    def get_items(self) -> list[Item]:
        try:
            response = self.s3.list_objects_v2(Bucket=self.bucket, Prefix="items/")
            if "Contents" not in response:
                return []

            items = []
            for obj in response["Contents"]:
                key = obj["Key"]
                res = self.s3.get_object(Bucket=self.bucket, Key=key)
                data = json.loads(res["Body"].read())
                items.append(Item.model_validate(data))
            return items
        except ClientError as e:
            log.error("minio_list_failed", error=str(e), bucket=self.bucket)
            raise

    def get_item(self, item_id: str) -> Item | None:
        key = f"items/{item_id}.json"
        try:
            res = self.s3.get_object(Bucket=self.bucket, Key=key)
            data = json.loads(res["Body"].read())
            return Item.model_validate(data)
        except ClientError as e:
            # Check if it is a missing key error
            err_code = e.response.get("Error", {}).get("Code", "")
            if err_code == "NoSuchKey":
                return None
            log.error("minio_get_failed", error=str(e), key=key)
            raise

    def save_item(self, item: Item) -> None:
        key = f"items/{item.id}.json"
        try:
            self.s3.put_object(
                Bucket=self.bucket,
                Key=key,
                Body=item.model_dump_json().encode("utf-8"),
                ContentType="application/json"
            )
            log.info("item_saved_to_minio", item_id=item.id)
        except ClientError as e:
            log.error("minio_save_failed", error=str(e), key=key)
            raise

    def delete_item(self, item_id: str) -> bool:
        key = f"items/{item_id}.json"
        try:
            self.s3.delete_object(Bucket=self.bucket, Key=key)
            log.info("item_deleted_from_minio", item_id=item_id)
            return True
        except ClientError as e:
            log.error("minio_delete_failed", error=str(e), key=key)
            return False
