from django.core.management.base import BaseCommand
import pandas as pd
from User.models import UserProfile

class Command(BaseCommand):
    help = "Import user data from Excel into UserProfile table"

    def handle(self, *args, **kwargs):
        df = pd.read_excel("user.xlsx")

        for _, row in df.iterrows():
            try:
                UserProfile.objects.create(
                    sl=int(row["sl"]) if not pd.isna(row["sl"]) else None,
                    qr_url=None if pd.isna(row.get("qr_url")) else row.get("qr_url"),
                    u_id=None if pd.isna(row.get("u_id")) else int(row.get("u_id")),
                    reg_no=row["reg_no"],
                    name=row.get("name"),
                    phone=None if pd.isna(row.get("Phone")) else str(row.get("Phone")),
                    duplicate=bool(row.get("duplicate")) if not pd.isna(row.get("duplicate")) else False,
                    gender=row.get("gender"),
                    age=None if pd.isna(row.get("age")) else int(row.get("age")),
                    dob=None if pd.isna(row.get("dob")) else row.get("dob"),
                    occupation=None if pd.isna(row.get("occupation")) else row.get("occupation"),
                    qt_status=row.get("qt_status"),
                    quantum=bool(row.get("quantum")) if not pd.isna(row.get("quantum")) else False,
                    quantier=bool(row.get("quantier")) if not pd.isna(row.get("quantier")) else False,
                    ardentier=bool(row.get("ardentier")) if not pd.isna(row.get("ardentier")) else False,
                    branch=None if pd.isna(row.get("branch")) else row.get("branch"),
                    job_status=bool(row.get("job_status")) if not pd.isna(row.get("job_status")) else False,
                    psyche_certificate=bool(row.get("psyche_certificate")) if not pd.isna(row.get("psyche_certificate")) else False,
                    sp=bool(row.get("sp")) if not pd.isna(row.get("sp")) else False,
                    group=None if pd.isna(row.get("group")) else row.get("group"),
                    call=None if pd.isna(row.get("call")) else row.get("call"),
                    sms=bool(row.get("sms")) if not pd.isna(row.get("sms")) else False,
                    color=None if pd.isna(row.get("color")) else row.get("color"),
                    barcode=bool(row.get("barcode")) if not pd.isna(row.get("barcode")) else False,
                    new_barcode=None if pd.isna(row.get("new_barcode")) else row.get("new_barcode"),
                    new_barcode_sl=None if pd.isna(row.get("new_bcode_sl")) else row.get("new_bcode_sl"),
                    barcode_delivery=bool(row.get("bcode_delivery")) if not pd.isna(row.get("bcode_delivery")) else False,
                    first_attend=None if pd.isna(row.get("first_attend")) else row.get("first_attend"),
                    last_attend=None if pd.isna(row.get("last_attend")) else row.get("last_attend"),
                    status=int(row.get("status")) if not pd.isna(row.get("status")) else 1,
                )
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"❌ Failed row {row['sl']}: {e}"))

        self.stdout.write(self.style.SUCCESS("✅ Users imported successfully!"))