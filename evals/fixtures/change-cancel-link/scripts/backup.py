"""Write a copy of the database to backup.sql. Run from cron every night."""
import subprocess

subprocess.run("sqlite3 roombook.db .dump > backup.sql", shell=True, check=True)
