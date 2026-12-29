# Deployment

The repository includes a Render Blueprint (`render.yaml`) for the Django web
service. It uses a persistent PostgreSQL database through `DATABASE_URL`; do
not rely on SQLite for a hosted instance because free web-service filesystems
are ephemeral.

To deploy:

1. Push this repository to GitHub.
2. Sign in to Render and create a Blueprint from the repository.
3. Create a PostgreSQL database with a free plan at a provider of your choice.
4. Set `DATABASE_URL` in the Render service to that database's connection URL.
   Enter it directly in Render's environment settings; do not commit it or
   send it in chat.
5. Deploy. Render generates `DJANGO_SECRET_KEY`; the app keeps `DEBUG` disabled.

The free hosting/database options and their limits can change. Confirm the
provider's current free-tier terms before creating resources.
