# Todo Application - Full Stack

A full-stack todo application with Angular frontend and Python/Flask backend with MySQL database, optimized for EC2 deployment.

## Tech Stack

- **Frontend**: Angular 10
- **Backend**: Python 3.11, Flask
- **Database**: MySQL 8.0
- **Deployment**: Docker, Docker Compose
- **Web Server**: Nginx

## Project Structure

```
test01/
├── backend/
│   ├── config/
│   │   └── database.py       # MySQL connection configuration
│   ├── migrations/
│   │   └── migrate.py        # Database migration script
│   ├── app.py               # Flask application
│   ├── requirements.txt     # Python dependencies
│   ├── Dockerfile
│   └── .env.example         # Environment variables template
├── frontend/
│   └── to-do/
│       ├── src/
│       │   └── app/
│       │       ├── todo.component.ts
│       │       ├── todo.component.html
│       │       ├── todo.component.css
│       │       ├── todo.service.ts
│       │       └── app.module.ts
│       ├── nginx.conf        # Nginx configuration
│       ├── Dockerfile
│       └── package.json
├── docker-compose.yml       # Docker Compose configuration
├── deploy.sh                # EC2 deployment script
└── README.md
```

## Local Development

### Prerequisites

- Python 3.11 or higher
- pip
- MySQL (v8.0)
- Node.js (v16 or higher) - for frontend only

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Update `.env` with your MySQL credentials:
```
PORT=3000
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=todo_db
DB_PORT=3306
FLASK_ENV=development
```

5. Run database migration:
```bash
python migrations/migrate.py
```

6. Start the server:
```bash
python app.py
```

The backend will run on `http://localhost:3000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend/to-do
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
ng serve
```

The frontend will run on `http://localhost:4200`

## Docker Deployment

### Using Docker Compose (Recommended)

1. Build and start all services:
```bash
docker-compose up -d --build
```

2. Run database migration:
```bash
docker-compose exec backend python migrations/migrate.py
```

3. Access the application:
- Frontend: `http://localhost`
- Backend API: `http://localhost:3000`

4. Stop services:
```bash
docker-compose down
```

### Individual Docker Containers

#### Backend
```bash
cd backend
docker build -t todo-backend .
docker run -p 3000:3000 --env-file .env todo-backend
```

#### Frontend
```bash
cd frontend/to-do
docker build -t todo-frontend .
docker run -p 80:80 todo-frontend
```

## EC2 Deployment

### Prerequisites

- AWS EC2 instance (Ubuntu 20.04 or later)
- SSH access to the instance
- Domain name (optional)

### Deployment Steps

1. **Connect to your EC2 instance:**
```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

2. **Update the system:**
```bash
sudo apt update && sudo apt upgrade -y
```

3. **Install Git:**
```bash
sudo apt install git -y
```

4. **Clone the repository:**
```bash
git clone <your-repository-url> todo-app
cd todo-app
```

5. **Make the deployment script executable:**
```bash
chmod +x deploy.sh
```

6. **Run the deployment script:**
```bash
./deploy.sh
```

The script will:
- Install Docker and Docker Compose
- Set up the application
- Run database migrations
- Python backend
- Start all services

### Manual EC2 Deployment

If you prefer manual deployment:

1. **Install Docker:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu
```

2. **Install Docker Compose:**
```bash
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

3. **Copy application files to EC2:**
```bash
scp -i your-key.pem -r backend frontend docker-compose.yml ubuntu@your-ec2-public-ip:/home/ubuntu/todo-app/
```

4. **On EC2, navigate to app directory:**
```bash
cd /home/ubuntu/todo-app
```

5. **Create .env file:**
```bash
cat > backend/.env << EOF
PORT=3000
DB_HOST=mysql
DB_USER=todo_user
DB_PASSWORD=todo_password
DB_NAME=todo_db
DB_PORT=3306
FLASK_ENV=production
EOF
```

6. **Start the application:**
```bash
docker-compose up -d --build
docker-compose exec backend python migrations/migrate.py
```

### Setting up Domain and SSL (Optional)

1. **Install Nginx on EC2:**
```bash
sudo apt install nginx -y
```

2. **Install Certbot for SSL:**
```bash
sudo apt install certbot python3-certbot-nginx -y
```

3. **Configure Nginx reverse proxy:**
```bash
sudo nano /etc/nginx/sites-available/todo-app
```

Add the following configuration:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

4. **Enable the site:**
```bash
sudo ln -s /etc/nginx/sites-available/todo-app /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

5. **Obtain SSL certificate:**
```bash
sudo certbot --nginx -d your-domain.com
```

## API Endpoints

### Todos

- `GET /api/todos` - Get all todos
- `GET /api/todos/:id` - Get a single todo
- `POST /api/todos` - Create a new todo
  - Body: `{ "title": "string", "description": "string" }`
- `PUT /api/todos/:id` - Update a todo
  - Body: `{ "title": "string", "description": "string", "completed": boolean }`
- `DELETE /api/todos/:id` - Delete a todo

### Health Check

- `GET /health` - Server health status

## Environment Variables

### Backend (.env)

- `PORT` - Server port (default: 3000)
- `DB_HOST` - MySQL host
- `DB_USER` - MySQL username
- `DB_PASSWORD` - MySQL password
- `DB_NAME` - Database name
- `DB_PORT` - MySQL port (default: 3306)
- `FLASK_ENV` - Flask environment (development/production)

## Troubleshooting

### Backend not connecting to MySQL

1. Check if MySQL is running:
```bash
docker-compose ps mysql
```

2. Check MySQL logs:
```bash
docker-compose logs mysql
```

3. Verify environment variables in backend/.env

### Frontend not connecting to backend

1. Check if backend is running:
```bash
docker-compose ps backend
```

2. Check backend logs:
```bash
docker-compose logs backend
```

3. Verify nginx configuration in frontend/nginx.conf

### Database migration fails

1. Ensure MySQL container is fully started:
```bash
docker-compose exec mysql mysql -u todo_user -ptodo_password -e "SHOW DATABASES;"
```

2. Re-run migration:
```bash
docker-compose exec backend npm run migrate
```

## Security Recommendations

1. Change default MySQL passwords in production
2. Use environment variables for sensitive data
3. Enable SSL/TLS for production
4. Configure firewall rules on EC2
5. Regularly update dependencies
6. Use secrets management for AWS (AWS Secrets Manager)

## Monitoring and Logs

### View application logs:
```bash
docker-compose logs -f
```

### View specific service logs:
```bash
docker-compose logs backend
docker-compose logs frontend
docker-compose logs mysql
```

### PM2 monitoring (if using PM2 directly):
```bash
pm2 monit
pm2 logs todo-backend
```

## Scaling

To scale the backend:

```bash
docker-compose up -d --scale backend=3
```

To scale with a load balancer, consider using AWS ALB or Nginx load balancing.

## Backup and Restore

### Backup database:
```bash
docker-compose exec mysql mysqldump -u todo_user -ptodo_password todo_db > backup.sql
```

### Restore database:
```bash
docker-compose exec -T mysql mysql -u todo_user -ptodo_password todo_db < backup.sql
```

## License

MIT

## Support

For issues and questions, please open an issue in the repository.
#   l o g g e r  
 #   d o c k e r - d e p l o y m e n t  
 