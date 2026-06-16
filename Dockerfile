# ==========================================
# GIAI ĐOẠN 1: BUILDER (Cài đặt thư viện phụ thuộc)
# ==========================================
FROM python:3.10-alpine AS builder
WORKDIR /app
# Biên dịch thư viện ra các file wheel cục bộ
RUN pip install --user flask redis

# ==========================================
# GIAI ĐOẠN 2: PRODUCTION (Chỉ bốc thư viện xịn sang chạy)
# ==========================================
FROM python:3.10-alpine
WORKDIR /app

# Copy toàn bộ thư viện đã cài từ giai đoạn 1 sang môi trường sạch
COPY --from=builder /root/.local /root/.local
COPY app.py .

# Cập nhật đường dẫn hệ thống để Python nhận diện thư viện
ENV PATH=/root/.local/bin:$PATH

EXPOSE 5000
CMD ["python", "app.py"]
