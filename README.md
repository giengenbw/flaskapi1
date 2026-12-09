<p align="center">
  <img src="assets/logo.png" alt="flaskapi1" width="128" />
</p>

<h1 align="center">flaskapi1</h1>

<p align="center">Small local Flask service, plus two standalone scripts that call a Hugging Face model.</p>

<p align="center">
  <a href="#readme-en"><img alt="English" src="https://img.shields.io/badge/English-EN-0F766E?style=for-the-badge" /></a>
  <a href="#readme-de"><img alt="Deutsch" src="https://img.shields.io/badge/Deutsch-DE-0F766E?style=for-the-badge" /></a>
  <a href="#readme-zh"><img alt="中文" src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87-ZH-0F766E?style=for-the-badge" /></a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-Flask-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img alt="version" src="https://img.shields.io/badge/version-n%2Fa-0F172A?style=flat-square" />
  <img alt="status" src="https://img.shields.io/badge/status-demo-0369A1?style=flat-square" />
</p>

<a id="readme-en"></a>

## English

### Overview

`flaskapi1` contains a minimal Flask application and two scripts that are not part of that application. The API returns JSON only. It does not read procurement files, connect to SAP, or call a language model.

### What it does

`app.py` defines three routes:

- `GET /` returns `{"status": "running", "message": "Flask API is working"}`.
- `GET /api/hello` returns a greeting. The query parameter `name` is optional and defaults to `World`.
- `POST /api/echo` reads `request.json` and returns it under `received`.

`test_hf.py` downloads `config.json` from the Hugging Face repository `Qwen/Qwen3-8B`. Before the download it replaces the default HTTPS context with `ssl._create_unverified_context`.

`trans1.py` builds a `transformers` text-generation pipeline for `Qwen/Qwen3-8B`, runs it on the prompt `你好`, and prints the result. Neither script is imported by `app.py`.

### Repository layout

```text
app.py        Flask application
test_hf.py    Hugging Face download check
trans1.py     Local text-generation call
README.md
```

There is no dependency file and no `LICENSE` file.

### Requirements

- Python 3.
- `flask` to run `app.py`.
- `huggingface_hub` to run `test_hf.py`.
- `transformers`, and a machine that can load `Qwen/Qwen3-8B`, to run `trans1.py`.

Package versions are not pinned in this repository.

### Quick start

```bash
python -m pip install flask
python app.py
```

The application starts with `host="0.0.0.0"`, `port=5000`, and `debug=True`.

```bash
curl http://127.0.0.1:5000/
curl "http://127.0.0.1:5000/api/hello?name=Ada"
curl -X POST http://127.0.0.1:5000/api/echo -H "Content-Type: application/json" -d "{\"text\":\"ping\"}"
```

### Notes

- Do not expose this process on a network. Debug mode and `0.0.0.0` are for a local experiment only.
- `test_hf.py` disables TLS certificate verification. Do not copy that pattern into other tools.
- The model scripts download remote content on first use. This repository stores no token.
- `trans1.py` is a generation demo, not an API route.

<a id="readme-de"></a>

## Deutsch

### Überblick

`flaskapi1` enthält eine minimale Flask-Anwendung und zwei Skripte, die nicht zu dieser Anwendung gehören. Die API liefert ausschließlich JSON. Sie liest keine Beschaffungsdateien, verbindet sich nicht mit SAP und ruft kein Sprachmodell auf.

### Funktion

`app.py` definiert drei Routen:

- `GET /` liefert `{"status": "running", "message": "Flask API is working"}`.
- `GET /api/hello` liefert eine Begrüßung. Der Abfrageparameter `name` ist optional und lautet standardmäßig `World`.
- `POST /api/echo` liest `request.json` und gibt den Inhalt unter `received` zurück.

`test_hf.py` lädt `config.json` aus dem Hugging-Face-Repository `Qwen/Qwen3-8B`. Vor dem Download ersetzt das Skript den Standard-HTTPS-Kontext durch `ssl._create_unverified_context`.

`trans1.py` erzeugt eine `transformers`-Pipeline für Textgenerierung mit `Qwen/Qwen3-8B`, führt sie mit der Eingabe `你好` aus und gibt das Ergebnis aus. Keines der beiden Skripte wird von `app.py` importiert.

### Verzeichnisstruktur

```text
app.py        Flask-Anwendung
test_hf.py    Download-Prüfung gegen Hugging Face
trans1.py     Lokaler Textgenerierungsaufruf
README.md
```

Es gibt weder eine Abhängigkeitsdatei noch eine `LICENSE`-Datei.

### Voraussetzungen

- Python 3.
- `flask` für `app.py`.
- `huggingface_hub` für `test_hf.py`.
- `transformers` und eine Umgebung, die `Qwen/Qwen3-8B` laden kann, für `trans1.py`.

Paketversionen sind in diesem Repository nicht festgelegt.

### Schnellstart

```bash
python -m pip install flask
python app.py
```

Die Anwendung startet mit `host="0.0.0.0"`, `port=5000` und `debug=True`.

```bash
curl http://127.0.0.1:5000/
curl "http://127.0.0.1:5000/api/hello?name=Ada"
curl -X POST http://127.0.0.1:5000/api/echo -H "Content-Type: application/json" -d "{\"text\":\"ping\"}"
```

### Hinweise

- Diesen Prozess nicht im Netzwerk freigeben. Debug-Modus und `0.0.0.0` sind nur für einen lokalen Versuch vorgesehen.
- `test_hf.py` deaktiviert die TLS-Zertifikatsprüfung. Dieses Muster nicht in andere Werkzeuge übernehmen.
- Die Modellskripte laden beim ersten Lauf entfernte Inhalte herunter. Ein Token liegt in diesem Repository nicht.
- `trans1.py` ist eine Generierungsprobe, keine API-Route.

<a id="readme-zh"></a>

## 中文

### 概述

`flaskapi1` 包含一个最小的 Flask 应用，以及两个不属于该应用的独立脚本。API 只返回 JSON。它不读取采购文件，不连接 SAP，也不调用语言模型。

### 功能

`app.py` 定义三条路由：

- `GET /` 返回 `{"status": "running", "message": "Flask API is working"}`。
- `GET /api/hello` 返回问候。查询参数 `name` 可选，默认值为 `World`。
- `POST /api/echo` 读取 `request.json`，并放在 `received` 字段中返回。

`test_hf.py` 从 Hugging Face 仓库 `Qwen/Qwen3-8B` 下载 `config.json`。下载前，脚本用 `ssl._create_unverified_context` 替换默认 HTTPS 上下文。

`trans1.py` 为 `Qwen/Qwen3-8B` 创建 `transformers` 文本生成管道，对提示 `你好` 运行一次并打印结果。这两个脚本都不会被 `app.py` 导入。

### 仓库结构

```text
app.py        Flask 应用
test_hf.py    Hugging Face 下载检查
trans1.py     本地文本生成调用
README.md
```

仓库中没有依赖清单，也没有 `LICENSE` 文件。

### 环境要求

- Python 3。
- 运行 `app.py` 需要 `flask`。
- 运行 `test_hf.py` 需要 `huggingface_hub`。
- 运行 `trans1.py` 需要 `transformers`，以及能够加载 `Qwen/Qwen3-8B` 的环境。

本仓库未固定依赖版本。

### 快速开始

```bash
python -m pip install flask
python app.py
```

应用以 `host="0.0.0.0"`、`port=5000`、`debug=True` 启动。

```bash
curl http://127.0.0.1:5000/
curl "http://127.0.0.1:5000/api/hello?name=Ada"
curl -X POST http://127.0.0.1:5000/api/echo -H "Content-Type: application/json" -d "{\"text\":\"ping\"}"
```

### 说明

- 不要把该进程暴露到网络。调试模式和 `0.0.0.0` 只适用于本机试验。
- `test_hf.py` 关闭了 TLS 证书校验。不要把这种写法复制到其他工具。
- 模型脚本在首次运行时会下载远程内容。本仓库不保存令牌。
- `trans1.py` 是一次生成演示，不是 API 路由。
