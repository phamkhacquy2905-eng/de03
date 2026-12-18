\# de03 - User Manager (Python Flask \& MySQL 8)



Ung dung web quan ly danh sach `user(id, name)` phuc vu bai thi thuc hanh Phat trien phan mem ma nguon mo (De so 4 - SV: Pham Khac Quy, DH52301662).



\## Cach chay local (Docker Compose)

```bash

docker compose up -d --build

```

Mo trinh duyet tai `http://localhost:5000`. Database MySQL 8 luu tru ben vung bang named volume `de03\_db\_data`.



\## Cach chay tu Docker Hub

```bash

docker pull phamkhacquy2905/de03-flask:latest

docker run -d --name de03-standalone -p 5001:5000 phamkhacquy2905/de03-flask:latest

```

Mo `http://localhost:5001` (su dung SQLite mac dinh khi khong truyen `DB\_HOST`).



\## Cach deploy (GitHub Actions + Render.com)

1\. Tao Web Service tren Render.com (runtime: Docker, ket noi repo `de03`, branch `main`).

2\. Copy \*\*Deploy Hook\*\* trong Settings cua Render va them vao GitHub repo: \*\*Settings -> Secrets and variables -> Actions -> `RENDER\_DEPLOY\_HOOK\_URL`\*\*.

3\. Khi push len `main` hoac merge Pull Request, workflow `.github/workflows/ci-cd.yml` tu dong kiem tra cu phap Python, build Docker image va goi Deploy Hook de deploy len Render.

