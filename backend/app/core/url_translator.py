import logging
from typing import Optional

from app.core.config import settings

logger = logging.getLogger(__name__)

class URLTranslator:
    """
    Utility to translate internal container URLs to browser-accessible public URLs.
    Solves the 'Split-Horizon' networking issue (e.g., MinIO/S3).
    """

    @staticmethod
    def to_public(internal_url: str) -> str:
        """
        Translates an internal service URL (e.g. http://minio:9000/bucket) 
        to a public-facing URL (e.g. http://localhost:9000/bucket).
        """
        if not internal_url:
            return internal_url

        # Handle MinIO specifically
        internal_hostname = settings.MINIO_ENDPOINT.split(":")[0]
        public_hostname = settings.MINIO_PUBLIC_ENDPOINT.split(":")[0]
        public_port = settings.MINIO_PUBLIC_ENDPOINT.split(":")[1] if ":" in settings.MINIO_PUBLIC_ENDPOINT else "9000"

        if internal_hostname in internal_url:
            # Replace internal hostname/port with public ones
            translated = internal_url.replace(
                settings.MINIO_ENDPOINT, 
                settings.MINIO_PUBLIC_ENDPOINT
            )
            logger.debug(f"Translated internal URL {internal_url} to public {translated}")
            return translated

        return internal_url

    @staticmethod
    def to_internal(public_url: str) -> str:
        """
        Translates a public URL back to an internal service URL.
        Useful for server-side processing of browser-supplied links.
        """
        if not public_url:
            return public_url

        if settings.MINIO_PUBLIC_ENDPOINT in public_url:
            translated = public_url.replace(
                settings.MINIO_PUBLIC_ENDPOINT, 
                settings.MINIO_ENDPOINT
            )
            return translated

        return public_url

# Global instance for easy access
url_translator = URLTranslator()
