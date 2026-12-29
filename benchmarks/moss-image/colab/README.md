# MOSS Colab continuation notebooks

- [Base remaining 23](MOSS_Base_Remaining23_Colab.ipynb): T13–T20 and I01–I15; T01–T12 already measured and excluded.
- [Community 4-step 35](MOSS_Community_4step35_Colab.ipynb): 20 text-to-image plus 15 image-to-image; community merged Q4_0 checkpoint, not an official release.

Use a GPU runtime with at least 14 GB VRAM and 9.5 GiB available host RAM, plus model files and 5 GB disk reserve. L4/A100/T4 may work; actual runtime compatibility is not assumed. Run All with SMOKE_ONLY=True first, verify first output, set False and Run All. Each verified output is checkpointed with exact prompt, settings, timing and SHA-256; previously saved originals are skipped. Optional user-consented Google Drive backup is off by default. Both notebooks passed local syntax and dry-run checks of every exact case/fixture/command, but no Colab GPU inference was run during notebook preparation.
