FROM node:20-alpine AS builder

WORKDIR /app
COPY package*.json ./
# Install testing libraries + react
RUN npm install

COPY . .

# Run dev server by default or testing commands
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
