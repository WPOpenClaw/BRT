# TODO: Archive PyTorch Working Version

> **Status:** PENDING — check when 4080 is next online
> **Priority:** HIGH — deprecation announced, need to preserve working version
> **When:** Next Epsilon interview session (4080 will be on)

---

## Tasks

- [ ] Run `pip show torch` on the 4080 to get exact version
- [ ] Run `pip show torchvision torchaudio` for companion versions
- [ ] Run `python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.version.cuda)"` for full CUDA compatibility info
- [x] Check PyTorch deprecation timeline — **2.11.0 released 2026-03-23** with `>=0`-at-activation deprecation thread. Repo-side timestamp: WPOpenClaw/BRT PR #682 (opened 2026-04-23 by dependabot, head SHA `a820726b...`) bumps `torch>=2.2` → `torch>=2.11.0` in `warren/requirements.txt`; held open, not merged. See `THE_KERNEL_PROBLEM.md` Appendix and `bmax_versions/README.md`.
- [ ] Download source: `git clone --branch v<version> https://github.com/pytorch/pytorch.git`
- [ ] Or archive the wheel: `pip download torch==<version> --dest ./pytorch-archive/`
- [ ] Document in training protocol docs
- [ ] Note CUDA version + driver version on the 4080

## Why This Matters

The working PyTorch version on the 4080 trained all five (now six) BI models
to 168 epochs zero NaN. If PyTorch deprecates this version and the replacement
changes behaviour (floating point defaults, CUDA kernels, autograd internals),
the training protocol could break silently. Archiving the exact version
preserves reproducibility of the entire BI training chain.

## Info Needed from Repo / Announcements

- [ ] Which version is being deprecated
- [ ] When deprecation was announced
- [ ] What replaces it
- [ ] Whether fp32 behaviour changes in the replacement
- [ ] Whether bmax custom activation is affected
