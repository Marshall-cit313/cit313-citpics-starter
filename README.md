# CITPics

**Student:** Your Name Here
**Course:** CIT 313 Web Programming II, Spring 2027
**Bootstrap template used:** Template name and link here

## How to run

### In Codio (class default)

1. Menu **Run > Install Flask** (first time only).
2. Menu **Run > Run Flask**. Leave that terminal open.
3. Menu **Preview > CITPics (Box URL)** to open the site.

Edits show up when you refresh the preview. Press Ctrl+C in the terminal to stop the server.

### On your own computer (optional)

```
python -m venv venv
venv\Scripts\Activate.ps1        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug --port 3000
```

Open http://127.0.0.1:3000. Or with Docker: `docker compose up` and open http://127.0.0.1:5000.

## Pages

| Page | URL |
| --- | --- |
| Home | / |
| Log in | /login |
| (add the rest of your pages here) | |

## Screenshot

(Add a screenshot of your home page here.)
