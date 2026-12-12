FROM python:3.12-slim
# poppler: PDF → 이미지, libgl/glib: homr가 쓰는 이미지 라이브러리용
RUN apt-get update && apt-get install -y --no-install-recommends poppler-utils libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir "homr[cpu]"
WORKDIR /app
COPY server.py /app/server.py
# 모델을 미리 받아 두려는 시도 (실패해도 괜찮아요: 첫 요청 때 받아요)
RUN python -c "import struct,zlib;w=h=64;raw=b''.join(b'\x00'+b'\xff'*w for _ in range(h));c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff);open('/tmp/w.png','wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,0,0,0,0))+c(b'IDAT',zlib.compress(raw))+c(b'IEND',b''))" \
    && (homr /tmp/w.png || true)
ENV PORT=8080
CMD ["python", "/app/server.py"]
