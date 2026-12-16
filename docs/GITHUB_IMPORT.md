# Import the complete local Git history into GitHub

The private repository is `https://github.com/AgentZarif/superatom-paper-research`.

The connected GitHub integration can commit UTF-8 files but does not provide an authenticated local `git push` operation or a binary-file upload operation. The local Git bundle is therefore the complete import, including binary data and figures.

## Complete import

1. Download `superatom-paper-research-full.bundle` from the ChatGPT conversation.
2. Clone the bundle:

   ```bash
   git clone --branch main /path/to/superatom-paper-research-full.bundle superatom-paper-research
   cd superatom-paper-research
   ```

3. Add the private GitHub repository and push the complete branch:

   ```bash
   git remote add origin https://github.com/AgentZarif/superatom-paper-research.git
   git push --force -u origin main
   ```

The `--force` is necessary because the remote may already contain bootstrap documentation commits. It replaces that small bootstrap history with the complete local history; it does not make the repository public.

## Testing the updated source ZIP with the current exact solver

The maintained exact solver now lives in the installable package at `superatom_ti/_exact.py`. The tracked `code/ti_exact.py` is a compatibility shim for the historical scripts.

If you are testing the original ZIP snapshot rather than installing this Git repository, copy both the package and the shim into the extracted source project:

```bash
cp -R superatom_ti source-extracted/PRB_TI_Sphere_Research/superatom_ti
cp code/ti_exact.py source-extracted/PRB_TI_Sphere_Research/code/ti_exact.py
cd source-extracted/PRB_TI_Sphere_Research
python code/tests.py
python code/tests_upgrades.py
python research_code/verify_zero_mode_crossings.py
```

For the new command-line toolkit itself, work from the repository root and install it with `python -m pip install -e .`. See [TOOL_GUIDE.md](TOOL_GUIDE.md).
