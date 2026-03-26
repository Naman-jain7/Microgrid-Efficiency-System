from app.core.supabase_db import supabase
from io import BytesIO


def upload_report_bytes(file_bytes: bytes, file_name: str):
    try:
        # upload
        supabase.storage.from_("reports").upload(
            path=file_name,
            file=BytesIO(file_bytes),
            file_options={"content-type": "application/pdf"},
        )

        # generate signed URL
        res = supabase.storage.from_("reports").create_signed_url(file_name, 3600)

        if not res or "signedURL" not in res:
            raise Exception("Failed to generate signed URL")

        return res["signedURL"]

    except Exception as e:
        raise Exception(f"Storage upload failed: {str(e)}")
