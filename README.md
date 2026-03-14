# bug bounty management system

tkinter desktop app over an oracle 23 schema. companies post programs, hackers file submissions, admins approve and pay out.

## run

```bash
docker compose up -d
docker exec -i oracle-db sqlplus system/bugbounty@//localhost:1521/FREEPDB1 <<< "CREATE USER bugbounty IDENTIFIED BY bugbounty; GRANT CONNECT,RESOURCE,UNLIMITED TABLESPACE TO bugbounty; EXIT;"
docker exec -i oracle-db sqlplus bugbounty/bugbounty@//localhost:1521/FREEPDB1 < setup_oracle.sql
pip install -r requirements.txt
python main.py
```

schema and entity diagram in `setup_oracle.sql` and `erd.mmd`.
