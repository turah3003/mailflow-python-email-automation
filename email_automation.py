import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))


def kirim_email(tujuan, subjek, isi_pesan):
    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("ERROR: EMAIL_ADDRESS atau EMAIL_PASSWORD belum diisi di file .env")
        return

    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = tujuan
    msg["Subject"] = subjek

    msg.attach(MIMEText(isi_pesan, "plain", "utf-8"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, tujuan, msg.as_string())
        server.quit()

        print("Email berhasil dikirim.")
        print(f"Dari   : {EMAIL_ADDRESS}")
        print(f"Tujuan : {tujuan}")
        print(f"Subjek : {subjek}")

    except Exception as e:
        print("Gagal mengirim email.")
        print(f"Error: {e}")


def menu():
    print("=" * 45)
    print(" PYTHON EMAIL AUTOMATION")
    print("=" * 45)

    tujuan = input("Masukkan email tujuan: ")
    subjek = input("Masukkan subjek email: ")

    print("\nMasukkan isi pesan:")
    isi_pesan = input("> ")

    konfirmasi = input("\nKirim email sekarang? (y/n): ")

    if konfirmasi.lower() == "y":
        kirim_email(tujuan, subjek, isi_pesan)
    else:
        print("Pengiriman dibatalkan.")


if __name__ == "__main__":
    menu()