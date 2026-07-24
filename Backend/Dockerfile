# Use official Node.js runtime based on Debian Bookworm Slim
FROM node:20-bookworm-slim

# Install system dependencies:
# - python3 and pip for running ML scripts
# - python-is-python3 to symlink python -> python3
# - build-essential and python3-dev for building native code if required
# - libgomp1 for OpenMP (required by scikit-learn, numpy, etc.)
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    python3-venv \
    python-is-python3 \
    build-essential \
    python3-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Set environment variables
ENV PYTHON_COMMAND=python3
ENV PORT=8080
ENV NODE_ENV=production

# Set directory
WORKDIR /app

# Copy package configuration
COPY package*.json ./

# Install npm production dependencies
RUN npm ci --only=production

# Copy requirements.txt
COPY requirements.txt ./

# Install Python requirements system-wide
# We use --break-system-packages as this is a dedicated container environment
RUN pip3 install --no-cache-dir --break-system-packages -r requirements.txt

# Copy application source code
COPY . .

# Expose port 8080
EXPOSE 8080

# Start server
CMD ["node", "--experimental-json-modules", "index.js"]
