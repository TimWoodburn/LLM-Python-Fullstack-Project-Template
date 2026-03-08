FROM mcr.microsoft.com/playwright:v1.45.0-jammy

WORKDIR /e2e

COPY package*.json ./
RUN npm install

COPY . .

# playwright install --with-deps is already part of the image, 
# but we might need to ensure browsers are there if we were using a slimmer one.
# For this image, it's usually pre-installed.

CMD ["./node_modules/.bin/playwright", "test"]
