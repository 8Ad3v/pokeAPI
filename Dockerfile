
FROM postgres:15-alpine

ENV POSTGRES_USER=admin
ENV POSTGRES_PASSWORD=secretpassword
ENV POSTGRES_DB=pokedex_tpci

COPY init_db.sql /docker-entrypoint-initdb.d/init.sql

EXPOSE 5432