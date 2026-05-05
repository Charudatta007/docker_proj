#base image
#------stage1--------


FROM python:3.11 AS backend-builder

#working dir
WORKDIR /app

#copy code to continer
COPY . .
#
RUN pip install -r requirements.txt

EXPOSE 5000

#stage 2 ----------------
FROM python:3.11-slim

WORKDIR /app

COPY --from=backend-builder /usr/local/lib/python3.11/site-packages/ /usr/local/lib/python3.11/site-packages/

COPY --from=backend-builder /app /app

CMD ["python","app.py"]
