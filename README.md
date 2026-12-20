# AirBnB Clone v2

This project extends the AirBnB clone with MySQL database persistence (`DBStorage` via SQLAlchemy), an enhanced command interpreter (`console.py`), web static deployment scripts, and a Flask web application (`web_flask`).

## Authors

- Justin Majetich
- Ezra Nobrega
- Pirate13Thebes Gnagne
- Grace Umwiza

## Environment Variables

- `HBNB_ENV`: `dev` or `test`
- `HBNB_MYSQL_USER`: MySQL username
- `HBNB_MYSQL_PWD`: MySQL password
- `HBNB_MYSQL_HOST`: MySQL host (e.g. `localhost`)
- `HBNB_MYSQL_DB`: MySQL database name
- `HBNB_TYPE_STORAGE`: `file` (`FileStorage`) or `db` (`DBStorage`)

## Running Tests

```bash
python3 -m unittest discover tests
```
