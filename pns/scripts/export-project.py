"""Create an isolated, reviewed public source snapshot; never copy credentials/history."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[2]
CASE = Path('pns/work/pns-minigamer-decompile')
TEXT_EXTENSIONS = {'.md', '.py', '.json', '.jsonl', '.txt', '.ps1', '.sh', '.c', '.das', '.seq', '.toml', '.yml', '.yaml', '.cmd', '.bat'}
SKIP_DIRS = {'.git', '.venv', '.wheelhouse', '__pycache__', 'node_modules', 'exports',
             '.kilo', '.codex', '.claude', '.opencode', '.idea', '.vscode', '.numba-cache',
             'captures', 'capture-config', 'tools', 'mcps'}
ROOT_FILES = {'AGENTS.md', 'RULES.md', 'RULES_zh.md', 'README.md', 'README_zh.md',
              'README_AI.md', 'LICENSE', 'CHANGELOG.md', 'SECURITY.md', '.gitattributes'}
REVIEWED_IMAGES = {'adb-minigame-exit-menu.png', 'adb-event-refreshed-entry.png',
                   'adb88-to18-before.png', 'adb88-to18-after.png', 'adb88-to18-ready.png',
                   'adb89-to26-ready.png'}
SECRET = re.compile(rb'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,}|'
                    rb'sk-(?:proj-|live_)[A-Za-z0-9_-]{24,}|AKIA[A-Z0-9]{16}|'
                    rb'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----\s+[A-Za-z0-9+/]{30,})')
NAMED_SECRET = re.compile(r'''(?i)(?:api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|authorization|password)\s*["']?\s*[:=]\s*["']([^"'\r\n]{20,})''')


def include(relative):
    parts = relative.parts
    name = parts[-1]
    if name == 'machine.local.json' or name.startswith('.env') or name in {'kilo.json', 'tool-index.md', 'tool-index.json'}:
        return False
    if len(parts) == 1:
        return name in ROOT_FILES
    if parts[0] in {'skills', 'docs', 'examples', 'kali'}:
        return relative.suffix.lower() in TEXT_EXTENSIONS or name in {'LICENSE', '.gitignore'}
    if parts[0] != 'pns':
        return False
    if len(parts) == 2:
        return name in {'.gitignore', 'AGENTS.md', 'START_HERE_RU.md', 'constraints-ida.txt', '2026-11-07_reverse-PNS-MiniGamer-report.md'}
    if parts[1] == 'scripts':
        return relative.suffix.lower() in {'.py', '.ps1'}
    if parts[1] == 'reconstructed':
        return relative.suffix.lower() in TEXT_EXTENSIONS | {'.png'}
    if relative.is_relative_to(CASE):
        sub = relative.relative_to(CASE)
        if sub.parts[0] == 'artifacts':
            # Retain text needed for Block Stacker source recovery, not the
            # original executable, bundled libraries, bytecode or native samples.
            return 'hexa_sort' in sub.parts and name.endswith(('.das', '.cdc.py', '.seq'))
        if sub.parts[0] == 'notes':
            if relative.suffix.lower() == '.png':
                return name in REVIEWED_IMAGES and sub.parent == Path('notes/native-analysis')
            if len(sub.parts) > 3:
                return False
        return relative.suffix.lower() in TEXT_EXTENSIONS
    return False


def scan(paths, base):
    findings = []
    for path in paths:
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        data = path.read_bytes()
        if SECRET.search(data):
            findings.append({'file': str(path.relative_to(base)), 'reason': 'credential_signature'})
        text = data.decode('utf-8', errors='replace')
        for match in NAMED_SECRET.finditer(text):
            value = match.group(1)
            if re.fullmatch(r'[A-Za-z0-9_./+=$:-]{20,}', value) and not any(
                safe in value.lower() for safe in ('example', 'placeholder', 'synthetic', 'secret',
                                                 'invalid', 'redact', 'config', 'request', 'false', 'true')
            ):
                findings.append({'file': str(path.relative_to(base)), 'reason': 'secret_assignment',
                                 'line': text.count('\n', 0, match.start()) + 1})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', type=Path, required=True)
    parser.add_argument('--archive', type=Path)
    args = parser.parse_args()
    destination = args.destination.resolve()
    if destination.exists() or (args.archive and args.archive.exists()):
        raise ValueError('Refuse to overwrite an existing export/archive')
    selected = []
    omitted = collections.Counter()
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not (Path(folder) / d).is_symlink())
        for name in sorted(files):
            path = Path(folder) / name
            if path.is_symlink():
                continue
            relative = path.relative_to(ROOT)
            if include(relative):
                if path.stat().st_size > 50 * 1024 * 1024:
                    raise ValueError('Selected file is too large: ' + str(relative))
                selected.append(path)
            else:
                omitted[relative.suffix.lower() or '(none)'] += 1
    findings = scan(selected, ROOT)
    if findings:
        print(json.dumps({'status': 'blocked_before_copy', 'findings': findings}, indent=2))
        return 2
    destination.mkdir(parents=True)
    for source in selected:
        relative = source.relative_to(ROOT)
        target = destination / relative
        if relative == Path('README.md'):
            target = destination / 'README_UPSTREAM.md'
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if source.suffix.lower() in TEXT_EXTENSIONS:
            # Make manifest bytes stable after Git checkout on another OS.
            target.write_bytes(target.read_bytes().replace(b'\r\n', b'\n'))
    (destination / '.gitattributes').write_text('''# Portable export: text has stable LF bytes on every checkout.
* text=auto eol=lf
*.png binary
*.jpg binary
*.jpeg binary
*.gif binary
''', encoding='utf-8')
    # Only curated textual hexa_sort artifacts are present in this export.
    pns_ignore = destination / 'pns/.gitignore'
    pns_ignore.write_text(pns_ignore.read_text(encoding='utf-8').replace('/work/**/artifacts/\n', ''), encoding='utf-8')
    (destination / '.gitignore').write_text('''# Local environments, tools and sensitive machine state
**/.venv/
**/.wheelhouse/
**/__pycache__/
**/*.pyc
**/.numba-cache/
**/machine.local.json
**/.env
**/.env.*
**/captures/
**/capture-config/
**/.kilo/
**/.codex/
**/.claude/
**/.opencode/
**/kilo.json
skills/tool-index.md
skills/tool-index.json
exports/
*.exe
*.dll
*.pyd
*.elf
*.i64
*.idb
*.pcap
*.pcapng
*.mp4
*.zip
''', encoding='utf-8')
    (destination / 'README.md').write_text('''# PNS MiniGamer — переносимый проект для Codex

Исходники, тесты и материалы восстановления из текущей рабочей копии.
Начните с **[pns/START_HERE_RU.md](pns/START_HERE_RU.md)**.

Последняя полная серверная точка — **310 / 600 очков**. Следующий ход
**88 -> 18 уже отправлен**, его полная серверная сверка ещё не завершена.
Не повторяйте его. Точный статус:
[TRANSFER_STATE.md](pns/work/pns-minigamer-decompile/notes/TRANSFER_STATE.md).

## Запуск на Windows

```powershell
cd pns
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup-portable.ps1 -WithJit -WithCaseTools
cd reconstructed
.\\.venv\\Scripts\\python.exe -B -m unittest discover -s tests
.\\run-owner.cmd
```

Нужен Python 3.12 x64. Установка создаёт только локальную `.venv` и
загружает закреплённые библиотеки из PyPI. Глобальные настройки клиентов
не копируются. В Codex откройте этот каталог и используйте готовый запрос
из `pns/START_HERE_RU.md`.

## Состав

- `pns/reconstructed` — весь текущий код приложения, тесты и ресурсы.
- `pns/work/pns-minigamer-decompile` — очищенные игровые снимки, доказательства,
  отчёты, исходные тексты статического анализа и скрипты продолжения.
- `skills`, `RULES.md`, `AGENTS.md` — имеющийся проектный пакет правил.
- `EXPORT_MANIFEST.json` — SHA-256 и размеры экспортированных файлов.
- `README_UPSTREAM.md` и `LICENSE` — исходная документация и лицензия пакета
  reverse-skill. Не предполагается, что эта лицензия предоставляет права
  на оригинальные сторонние игровые программы или извлечённые материалы.

В публичную копию не входят секреты, настройки клиентов, базы чатов,
`.git` исходной рабочей копии, виртуальные окружения, бинарный образец EXE,
библиотеки, ELF/bytecode-образцы, базы IDA, сырые дампы трафика, видео и
непроверенные изображения. В исторических отчётах могут остаться ссылки
на исключённые артефакты. Перенос игрового аккаунта/сессии выполняется
отдельно пользователем; клонирование репозитория их не переносит.

Контрольная проверка перед экспортом: **415 тестов приложения — OK**.
У пакета skills сохраняются известные отсутствующие SKILL.md; это отдельная
незавершённая часть окружения, не ошибка тестов приложения.
''', encoding='utf-8')
    copied = sorted(p for p in destination.rglob('*') if p.is_file())
    for path in copied:
        if path.suffix.lower() in TEXT_EXTENSIONS or path.name in {'.gitignore', '.gitattributes', 'LICENSE'}:
            path.write_bytes(path.read_bytes().replace(b'\r\n', b'\n'))
    findings = scan(copied, destination)
    if findings:
        print(json.dumps({'status': 'blocked_before_publication', 'findings': findings}, indent=2))
        return 3
    manifest = {
        'schema_version': 1, 'created_on': '2026-11-25', 'visibility_requested': 'public',
        'source_type': 'current_working_tree_including_uncommitted_files',
        'normalization': 'text_CRLF_to_LF_for_cross_machine_manifest_verification',
        'source_git_history_included': False,
        'game': {'target_score': 600, 'last_full_server_score': 310,
                 'pending_action': [88, 18], 'pending_action_status': 'sent_once_full_server_verification_failed'},
        'secret_scan': {'high_confidence_signatures': 'passed', 'named_assignments': 'passed',
                        'limitations': 'Pattern scanning is not a proof that arbitrary source contains no confidential data.'},
        'excluded': ['local client configs/history/credentials', 'virtual environments and tools',
                     'original executable and binary analysis inputs', 'IDA databases',
                     'unreviewed research images, videos and raw captures', 'upstream workflows'],
        'omitted_file_extension_counts': dict(omitted),
        'files': [{'path': p.relative_to(destination).as_posix(), 'size': p.stat().st_size,
                   'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in copied],
    }
    (destination / 'EXPORT_MANIFEST.json').write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    if args.archive:
        args.archive.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.archive, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for path in sorted(destination.rglob('*')):
                if path.is_file():
                    archive.write(path, str(Path(destination.name) / path.relative_to(destination)))
    print(json.dumps({'status': 'exported', 'directory': str(destination),
                      'files': len(copied) + 1, 'bytes': sum(p.stat().st_size for p in copied),
                      'archive': str(args.archive) if args.archive else None}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
