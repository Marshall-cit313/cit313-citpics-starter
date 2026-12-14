# CITPics

**Student:** Your Name Here
**Course:** CIT 313 Web Programming II, Spring 2027
**Bootstrap template used:** Template name and link here

## How to run

### In GitHub Codespaces (class default)

Open your repo on GitHub, then **Code > Codespaces > Create codespace on main**. It opens VS Code in your browser with everything installed. Flask is installed for you the first time.

1. Menu **Terminal > Run Task... > Run Flask** (or type `python3 -m flask --app app run --debug --port 3000`). Leave that terminal open.
2. The site opens in a new tab. If it doesn't, open the **Ports** tab and click the globe icon next to port 3000.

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
