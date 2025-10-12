.PHONY: build up down restart logs shell migrate test clean

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

shell:
	docker-compose exec web python manage.py shell

migrate:
	docker-compose exec web python manage.py migrate

test:
	docker-compose exec web python manage.py test

clean:
	docker-compose down -v --remove-orphans
	docker system prune -f
