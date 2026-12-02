#!/usr/bin/env python3
"""Dit des phrases à voix haute, sur macOS, Windows ou Linux.

Usage :
    python3 parler.py "What you want to hear"          (anglais)
    python3 parler.py --fr "Une explication en français"
    python3 parler.py --fr "Explication" --en "Sentence"  (l'une après l'autre)
    python3 parler.py --essai --en "Hello"             (affiche la commande, ne parle pas)

Voix utilisées :
    macOS   : say, avec la meilleure voix installée (Premium, puis Enhanced) ;
    Windows : la synthèse vocale de Windows (System.Speech, via PowerShell) ;
    Linux   : espeak-ng, sinon spd-say (speech-dispatcher), sinon espeak.

Pour imposer une voix, écris son nom exact dans le fichier `.voix` (anglais)
ou `.voix-fr` (français), à côté de ce script.
    macOS   : say -v '?' liste les voix (ex. « Ava (Enhanced) ») ;
    Windows : le nom affiché dans Paramètres, Heure et langue, Voix
              (ex. « Microsoft Zira Desktop ») ;
    Linux   : espeak-ng --voices (ex. « en-gb », « fr »).
Si aucune voix n'est disponible, le texte reste simplement écrit.
"""
import base64
import os
import platform
import shutil
import subprocess
import sys

DOSSIER = os.path.dirname(os.path.abspath(__file__))
ESSAI = False


def systeme():
    s = os.environ.get("PARLER_SYSTEME") or platform.system()
    return {"Darwin": "mac", "Windows": "windows"}.get(s, "linux")


def voix_imposee(langue):
    fichier = os.path.join(DOSSIER, ".voix" if langue == "en" else ".voix-fr")
    if os.path.exists(fichier):
        with open(fichier, encoding="utf-8") as f:
            v = f.readline().strip()
        if v:
            return v
    return None


def lancer(cmd, env=None):
    if ESSAI:
        print(" ".join(cmd))
        return
    try:
        subprocess.run(cmd, env=env, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, check=False)
    except OSError:
        pass


# macOS ---------------------------------------------------------------------

def voix_mac(langue):
    try:
        lignes = subprocess.run(["say", "-v", "?"], capture_output=True,
                                text=True).stdout.splitlines()
    except OSError:
        return None
    # Ordre : voix Premium, puis Enhanced (neuronales), puis les voix classiques
    # correctes, puis n'importe quelle voix de la langue.
    if langue == "en":
        ordre = [("Premium)", "en_GB"), ("Enhanced)", "en_GB"),
                 ("Premium)", "en_US"), ("Enhanced)", "en_US"),
                 ("Daniel", "en_GB"), ("Samantha", "en_US"),
                 ("", "en_GB"), ("", "en_US")]
    else:
        ordre = [("Premium)", "fr_FR"), ("Enhanced)", "fr_FR"),
                 ("Thomas", "fr_FR"), ("Amélie", "fr_CA"), ("", "fr_FR")]
    for motif, code in ordre:
        for l in lignes:
            # Format : « Jamie (Premium)     en_GB    # Hello... »
            avant, trouve, _ = l.partition(code)
            if trouve and motif in avant:
                return avant.strip()
    return None


def dire_mac(texte, langue):
    voix = voix_imposee(langue) or voix_mac(langue)
    debit = os.environ.get("DEBIT") or ("170" if langue == "en" else "185")
    cmd = ["say", "-r", debit]
    if voix:
        cmd += ["-v", voix]
    lancer(cmd + ["--", texte])


# Windows -------------------------------------------------------------------

PS = r"""
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voix = $env:PARLER_VOIX
if (-not $voix) {
  $v = $s.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Culture.Name -like ($env:PARLER_LANGUE + '-*') } | Select-Object -First 1
  if ($v) { $voix = $v.VoiceInfo.Name }
}
if ($voix) { try { $s.SelectVoice($voix) } catch {} }
$s.Rate = [int]$env:PARLER_DEBIT
$s.Speak($env:PARLER_TEXTE)
"""


def dire_windows(texte, langue):
    ps = shutil.which("powershell") or shutil.which("pwsh") or "powershell"
    env = dict(os.environ, PARLER_TEXTE=texte, PARLER_LANGUE=langue,
               PARLER_VOIX=voix_imposee(langue) or "",
               PARLER_DEBIT=os.environ.get("DEBIT_WINDOWS", "-1"))
    code = base64.b64encode(PS.encode("utf-16-le")).decode("ascii")
    lancer([ps, "-NoProfile", "-NonInteractive", "-EncodedCommand", code], env=env)


# Linux ---------------------------------------------------------------------

def dire_linux(texte, langue):
    voix = voix_imposee(langue) or ("en-gb" if langue == "en" else "fr")
    if shutil.which("espeak-ng") or ESSAI:
        lancer(["espeak-ng", "-v", voix, "-s", "150", "--", texte])
    elif shutil.which("spd-say"):
        lancer(["spd-say", "-w", "-l", langue, "-r", "-20", "--", texte])
    elif shutil.which("espeak"):
        lancer(["espeak", "-v", voix, "-s", "150", "--", texte])
    else:
        print("parler.py : pas de synthèse vocale installée (espeak-ng conseillé)",
              file=sys.stderr)


def dire(texte, langue="en"):
    texte = (texte or "").strip()
    if not texte:
        return
    {"mac": dire_mac, "windows": dire_windows, "linux": dire_linux}[systeme()](texte, langue)


def main(args):
    global ESSAI
    a_dire = []
    langue = "en"
    for a in args:
        if a == "--essai":
            ESSAI = True
        elif a in ("--fr", "--en"):
            langue = a[2:]
        else:
            a_dire.append((a, langue))
            langue = "en"
    if not a_dire:
        print(__doc__, file=sys.stderr)
        return 1
    for texte, lang in a_dire:
        dire(texte, lang)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
