from io import BytesIO

from app.core.supabase_db import supabase


# In your storage service file
def upload_report_bytes(file_bytes: bytes, file_name: str, token: str = None):
    try:
        # CRITICAL: If a token is provided, authenticate the request
        if token:
            supabase.auth.set_session(token, "")

        # Upload raw bytes directly
        supabase.storage.from_("reports").upload(
            path=file_name,
            file=file_bytes,
            file_options={"content-type": "application/pdf", "upsert": "true"},
        )

        # Generate signed URL
        res = supabase.storage.from_("reports").create_signed_url(file_name, 3600)

        if not res or "signedURL" not in res:
            raise Exception("Failed to generate signed URL")

        return res["signedURL"]

    except Exception as e:
        raise Exception(f"Storage upload failed: {str(e)}")
