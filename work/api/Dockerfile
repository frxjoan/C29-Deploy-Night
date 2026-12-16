FROM node:20-alpine

# Set the working directory
WORKDIR /app

# Copy the manifest first to benefit from layer caching
COPY package.json ./

# Install dependencies during the build
RUN npm install

# Copy the API code
COPY server.js ./

# Document the internal port
EXPOSE 3000

# Start the app in the foreground
CMD ["npm", "start"]
