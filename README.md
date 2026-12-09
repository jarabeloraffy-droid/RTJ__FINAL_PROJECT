# RTJ Django

A Django portal for managing student and teacher records. Both apps run together in the student project; teacher records use a separate Django database alias that points to the same PostgreSQL database.

## Deploy on Render

This repository includes a Render Blueprint in `render.yaml`.

1. Push this repository to GitHub (steps below).
2. In Render, choose **New → Blueprint Instance**, connect the GitHub repository, then apply the Blueprint.
3. Render creates a web service and PostgreSQL database. The Blueprint generates `SECRET_KEY` and supplies `DATABASE_URL` automatically.
4. Open the deployed `.onrender.com` URL when the first deploy finishes.

The free Render PostgreSQL plan currently expires 30 days after creation. Upgrade the database or back up its data before it expires if you need to keep records long term. See [Render's free plan limits](https://render.com/docs/free).

To create an admin account, open the web service's Shell in Render and run:

```bash
python student_information_system/manage.py createsuperuser
```

Then use `/admin/` on the deployed site.

## Push to GitHub

Create an empty repository on GitHub, then from this project folder run (replace the URL):

```bash
git add .
git commit -m "Prepare Django app for deployment"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

If `origin` is already configured, skip the `git remote add origin` line. Keep `.env` out of Git; production settings are configured in the Render Blueprint.

## Run locally

Activate your virtual environment, install dependencies, then start the combined app:

```bash
pip install -r requirements.txt
python student_information_system/manage.py runserver
```

Set local PostgreSQL connection values in `.env` as needed. The sample variable names are in `.env.example`.
