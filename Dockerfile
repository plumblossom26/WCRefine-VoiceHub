FROM node:20-alpine
WORKDIR /app
COPY package.json ./
COPY src ./src
COPY catalog ./catalog
EXPOSE 8787
CMD ["node", "src/server.mjs"]

