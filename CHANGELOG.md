# Change log

Each released version of the note is pinned to an analysis commit in
`zjkjsd/inclusive_R_D`, tracked here and in each provenance block. The
analysis repository is referenced by commit SHA only and is not vendored
into this one.

## Version 0.5 (draft) — unreleased

Generic-BBbar model results (analysis branch `claude/tender-meitner-g5nvri`,
commit `2dcb357`, tuning tag
`kinematic-3d_CC+WC_run1+run2_nominal_b7_pid2_trim_fdtilt_mx`):
- Sec. 8 rewritten for the new model: decay types, tuning regions (the
  definition of Eq. `bbbar-region` changed), the 22 fitted parameters, M^2_miss
  and p_D + p_ell before and after the tuning in CC-comb and WC-comb (e and mu,
  Run 1 + Run 2), p-values and status. It replaces the family-weight table and
  the two `CR_BDTsb_e_mm2_{pre,post}Tuning_run1.png` plots, now removed.
- App. E: final parameter list, tuning procedure, fitted variables before and
  after the tuning (D-mass signal region and sidebands), deviances, WC-tight
  validation, known limitations and the 4.8% transfer uncertainty. The
  composition figure and its numbers use the new tuning regions (analysis
  commits `772015d`, `d2f056b`).
- The 32 plots are redrawn at note size from the committed bin contents by the
  new `scripts/plot_bbbar_tuning.py`.
- Passages in other sections that described the family-weight tuning corrected
  to the new model, facts only: run dependence (Sec. 2), wrong-charge row of
  `tab:control-regions` (Sec. 7), generic-BBbar row and TBD (Sec. 9),
  propagation of the uncertainties (Sec. 10),
  cross-references and tuning-region wording (Secs. 4.3, 5.1, 5.4), run
  dependence and scope of the corrections (Sec. 6), measured modes and
  branching-fraction corrections (App. B; the first D_s0*(2317) ratio is 0.143),
  number of decay modes (Sec. 11).
- Vague words in the new text of Secs. 8 and 10 and Apps. B and E replaced by
  numbers from the committed analysis files.
- Formatting after the Overleaf revision of 2026-12-09 (`597d9fb`), prose
  unchanged: `\emph` for `{\it}`, one-line heading in Sec. 4, spacing and blank
  lines, figure path in Sec. 1; "Table xx" in Sec. 10 now an `\AnalysisTBD`.
  The bold "TBD (revised this sentence)" sentence of Sec. 8 described the
  n-body grouping, which no longer exists, and was dropped with it.

Format tidy-up after the Overleaf revision of 2026-11-19 (prose unchanged), and
a summary of the analysis repository's `docs/` (branch
`claude/eager-edison-v1cqhi`, commit `c2bb5c2`) in the appendices:
- Section files renamed to follow the section order after Control Regions
  moved before the BBbar section (`07_control_regions`, `08_bbbar_modeling`,
  `09_signal_extraction`, `10_systematics`); appendix files prefixed with
  their letter (`appendix_A_variables` ... `appendix_E_bbbar`).
- Figures renamed `<SR|CR>_<region>_<channel>_<variable>[_MC][_<cut>][_<run>]`
  (e.g. `CR_q2SB-DMsr_e_mm2_tightBDT_run1.png`); BDT input plots likewise.
  Channel/run confirmed by the analyst: data/MC plots are e, Run 1; signal-MC
  plots e, Run 1 + Run 2; generic-MC plots e, Run 1.
- Single-plot figures grouped into panel figures (`subcaption`): Sec. 3 fit
  variables (2x2), Sec. 7 q^2 sideband (2x2), D-mass sideband (2), off-resonance
  (2x2), Sec. 8 BBbar pre/post tuning (2), Sec. 9 l modes and tau modes (2 each).
  Original labels kept on the panels; captions kept verbatim with (a), (b), ...
- Fixed: duplicated labels and a duplicated figure in Sec. 7; an extra brace
  in the Fig. 2 caption; undefined `sec:fit:poi`; blank line in `authors.tex`
  that stopped a non-interactive build.  Notation made consistent
  (`\mmiss`, `\pdl`, `\emph`, `Eq.~\eqref`, units GeV^2/c^4 for M^2_miss).
  Headings: Title Case for sections, sentence case for subsections.
- ChangeLog in `note.tex` set as an unnumbered section before the to-do list.
  The Sec. 11 open issues, App. C ROC item and new items now use
  `\AnalysisTBD`/`\InProgress`, so they appear in the to-do list.
- New TBDs: Sec. 3 still refers to the deleted `tab:bcs-performance`; Sec. 8
  describes the old family-weight tuning, deprecated at `c2bb5c2`.
- New App. C.3 (BDT working-point optimization, from `docs/PLAN_A_SR_BDT_CUT.md`)
  and App. E (generic-BBbar regions, pre-tuning composition pies per region
  for e and mu, redrawn at note size from the analysis CSV by the new
  `scripts/plot_bbbar_composition.py`,
  reweighting model, tuning status; from `docs/PLAN_B_BBBAR_MODEL.md`,
  `docs/B2_COMPOSITION_REVIEW.md`).

BDT validation (Sec. 5.5, Appendix C):
- Data/MC comparison of all 28 candidate BDT input variables (17 used, 11
  dropped for mismodeling) from `figures/BDT_input_vars/`, supplied by the
  analysts. Run 1, electron channel, offline selection, $q^2 < 3$ and $D$-mass
  signal region, no BDT requirement, PID corrections only. Six plots go in
  the main text (new Fig. `fig:mva-datamc-main`) and the rest in the new
  Appendix C.2 (`app:mva:datamc`). The `sig_prob` output plot has the
  additional requirement `sig_prob > 0.5`. This closes the input-variable
  part of the Sec. 5.5 data/MC TBD; the ROC/efficiency TBD stays open.
- Training and validation curves (log-loss, `auc_mu`) of the nominal model
  (new `figures/LGBM_training_{multi_logloss,auc_mu}.png`, identical to
  `BDTs/LightGBM/lgbm_multiclass_v3_*.png` at analysis commit `f920910`).
  These close the Appendix C learning-curve TBD.

Sec. 3.5 (best-candidate selection) completed, closing its TBD: candidate
multiplicity plot for signal MC (new `figures/BCS_multiplicity_signalMC_e_looseBDT.png`)
and a table of multiplicity and correct-pick rate for $e$/$\mu$ and
`lgb_loose`/`lgb_tight`, from `Notebooks/Plotting/1_Plot_BFBDT_sigMC.ipynb`
at analysis commit `f920910` (newer than the `ad2f2ec` pinned elsewhere).

Overleaf revision by the analysts (commit `69f744d`), focused on physics
understanding and readability for reviewers outside the analysis team; many
TBD markers were resolved or removed and several passages rewritten or cut.
Followed by a tidy-up that changes no prose:
- Added an automatically generated to-do list after the table of contents
  (draft mode only), built from every `\AnalysisTBD`/`\InProgress` marker.
  It replaces the hand-maintained open-items appendix
  (`sections/appendix_open_items.tex`, whose text had already been removed
  on Overleaf, leaving only its provenance comment), which is deleted.
- The three informal open-item notes written in bold/red on Overleaf
  (Sec. 2 gap modes, Sec. 6 fake-D sideband corrections, Appendix D table
  placement) now use `\AnalysisTBD` with their wording unchanged, so they
  appear in the to-do list.
- Restored the Sec. 7 heading and `sec:bbbar` label (removed on Overleaf;
  six cross-references were left undefined); pointed the stale
  `sec:bbbar:rundep` reference at `sec:bbbar:tuning`, where the run
  dependence is now described; replaced the stale `sec:truth:closure`
  reference in Sec. 8 with a TBD, since the subsection it pointed to was
  removed.
- LaTeX comments brought in line with the edited text: provenance blocks
  moved to the float they describe (Fig. 1; the four MC fit-variable figures
  now in Sec. 3; Tables 4 and 6), orphaned blocks whose content was cut
  removed (Secs. 4, 5, 9, Appendix D), Sec. 7 provenance completed,
  commented-out prose removed (recoverable from git history).
- Fixed the Sec. 4 enumeration, which skipped item 8 after an item was cut.
- Removed the empty `sections/12_summary.tex` and its `\input`.
- Restored the executable bit on the scripts (lost in the Overleaf sync).

Corrections confirmed by the analyst:
- Sec. 1: the $D^{*}$ branching fractions are for $D^{*+} \to D^{+}\pi^{0}$
  and $D^{*+} \to D^{+}\gamma$ (previously written as $D^{*0}$ modes).
- Sec. 7 and Appendix B: the measured-hadronic family contains the 75 modes
  of `measured_pdg_list` with a PDG measurement (previously "150"); the
  remaining examined modes are commented out and fall into the unmeasured
  families.  Appendix B now explains how the list was built.
- Sec. 5: `KSFWV17` is a training input, not an excluded variable.
- Sec. 9.1: the generic-$B\bar{B}$ normalizations are currently fixed (as
  in Table 6), not free.
- Sec. 11: the combined sensitivity is quoted as $12.1\%$ only.
- Sec. 6: "Four further corrections" (previously "Two").
- Appendix D: removed the outdated stored-workspace table and its text.
- Appendices: removed material already covered in the main text (excluded
  BDT variables, selections defined in the main text, region-nomenclature
  table, family hierarchy, duplicated BDT TBDs, toy-machinery paragraph).
- Typos fixed and spelling standardized on American English throughout.
- AGENTS.md: Overleaf edits by the analysts are authoritative; American
  English; one-sentence-per-line rule dropped.
- Sec. 7 / Appendix B (follow-up): the measured-hadronic family is quoted as
  ~60 modes (14 of the 75 active entries are semileptonic and go to
  `BBbar_semileptonic`); the 150 entries of `measured_pdg_list` are the 75
  active modes plus a radiative counterpart for each, not all of which
  exist physically (those simply match no events).  The PDG branching-fraction
  correction applies only to the four $D_{s0}^{*}(2317)$ modes; the other
  measured modes are corrected only through the family weight.  New TBD: the
  measured-mode list covers only the most populated generated modes.

## Version 0.4 (draft) — unreleased (updated a fifth time)

Addressed one of two minor Codex findings from the latest PR #3 review (the
other, provenance for the gap-mode template-weight transformation in Sec. 8,
was called minor and left as-is per the analyst):
- Sec. 9's four-sibling-note gap-mode survey now carries its own local
  provenance block naming which of the four notes supports each bullet
  (`B2N_R(D)R(D*)_SLFEI_v5.pdf`, `B2N_R(D)R(D*)_hadFEI_v16.pdf`,
  `B2N_R(D*)_hadFEI_v8.pdf`, `B2N_inclusive_Vub_v11.pdf`), identified by
  searching each PDF's text for the specific claim attributed to it (exact
  phrase matches found for all four, e.g. SLFEI's "since their true
  composition is uncertain" and inclusive-Vub's "saturated by production via
  the D** resonances").

## Version 0.4 (draft) — unreleased (updated a fourth time)

Addressed two further minor Codex findings from a re-review of PR #3, both
confirmed minor by the analyst:
- Sec. 8's `pyhf_config` caption no longer says `bkg_fakeL`/`bkg_fakeTracks`
  have no stated plan; it now cross-references the plans already documented
  in Sec. 9.1 (`SystematicFramework` tool for `bkg_fakeL`, fallback ±50%
  `normsys` for `bkg_fakeTracks`), which had gone stale after that section
  was written.
- Sec. 11's combination paragraph now flags, right where the $12.1\%$ number
  appears, that the independence assumption is not yet established for the
  $D^{*}\tau\nu$/$D^{**}\tau\nu$ feed-down component; per the analyst this is
  a minor, noted caveat rather than a reason to withhold the preliminary
  number.

## Version 0.4 (draft) — unreleased (updated a third time)

Addressed a further Codex review round on PR #3, all four points confirmed or
clarified by the analyst:
- Sec. 8's discrepancy paragraph on the semitauonic template-sourcing rule
  trimmed: per the analyst, no need to record e-channel-specific test detail
  separately -- the sourcing rule (three semitauonic categories from
  signal-enriched MC, everything else generic) applies identically to both
  channels.
- Sec. 9's `bkg_combinatorial`/`bkg_hadronicB_secondaryL`/`bkg_fakeL` are now
  described as "fixed" (no normalisation modifier, not allowed to float)
  rather than "unconstrained", per the analyst's clarification that they will
  become constrained only once a `normsys` is implemented for them.
- Sec. 11's Table 7 caption and the $D^{*}\tau\nu$/$D^{**}\tau\nu$ row now
  state explicitly that this is a joint toggle of both modifiers together
  (the only exception to the one-modifier-at-a-time procedure), per the
  analyst's confirmation.
- Sec. 9's attribution of the $D^{*}\tau\nu$/$D^{**}\tau\nu$ ±10%/±30%
  priors corrected: per the analyst, these are external inputs from the
  uncertainty on the published $R(D^{*})$/$R(D^{**})$ measurements, not
  derived from the $D^{*}$-veto control sample (which Sec. 3 already states
  is not yet usable quantitatively, pending a slow-$\pi^{0}$ efficiency
  correction) -- resolving the contradiction Codex flagged. This in turn
  revealed a new, previously unnoticed issue: Sec. 11's justification for
  treating the two channels' systematic constraints as independent when
  combining relied on every constraint being a channel-specific
  control-sample result, which is no longer true for this one; Sec. 11
  now flags that if the same external $R(D^{*})$/$R(D^{**})$ uncertainty
  enters both channel fits, this component should be treated as correlated
  rather than independent, with a new TBD to confirm and, if so, correct
  the combination.

## Version 0.4 (draft) — unreleased (updated once more)

Addressed a further Codex review round on PR #3:
- Sec. 8's event-count table (Table 4) provenance now names the confirmed
  producing notebook (`Notebooks/3_fitting_cabinetry_2d_SR.ipynb`) and notes
  the counts are expected to shift slightly with the next basf2 release, per
  the analyst.
- Sec. 11's correlation-matrix caption (Fig. 14) now lists every
  currently-implemented modifier pruned from the plot by name
  (`bkg_fakeD_norm`, `bkg_continuum_norm`, `D*taunu_norm`, and the
  `staterror` nuisance parameters), not just two of them.
- Sec. 9's `bkg_fakeTracks` fallback ±50% `normsys` now carries its own
  provenance block (PLANNED) and organisational context: five of the six
  sibling Belle II semileptonic-tag notes use a 100% uncertainty convention
  for backgrounds with no direct measurement or control-sample comparison
  (the same situation `bkg_fakeTracks` is currently in), while one of them
  separately uses smaller, data-driven percentages once a control-sample
  comparison exists -- recorded as context for the analyst's own ±50%
  choice, not as a substitute value.
- CHANGELOG.md: per the analyst, versions are announced explicitly rather
  than pinned to a commit automatically; v0.4 is left as-is.

## Version 0.4 (draft) — unreleased (updated again)

Per the analyst: `bkg_fakeTracks` has no control-sample plan yet (no source
identified so far); if none is found, the fallback is to rely on the MC
shape and assign a large (~±50%) `normsys` rather than leave it fully
unconstrained. Also confirmed directly (resolving the discrepancy Codex
flagged): it *was* included in the sensitivity workspace with `staterror`
turned on, matching Fig. 7 — the generator's default exclusion just doesn't
describe this particular workspace. Sec. 9.1 updated accordingly; no longer
an unreconciled discrepancy.

## Version 0.4 (draft) — unreleased (updated)

Additional update: per a PR #3 review reply, added Sec. 9.1 documenting the
control-sample source for each systematic constraint (off-resonance for
continuum, BDT-sideband/wrong-charge for the two generic-BBbar categories,
the `SystematicFramework` tool for fake-lepton, $q^{2}$ sideband for the
normalisation modes, $D^{*}$-veto for $D^{*}\tau\nu$/$D^{**}\tau\nu$
feed-down), added the tool as a reference, and resolved the open combination
question in Sec. 11: since each control sample is reconstructed separately
per lepton channel, the resulting constraints are independent between the
$e$ and $\mu$ channels for the same reason their data statistics are, which
was the missing justification for combining the two channels'
uncertainties as independent measurements.



Documents the sensitivity-calculation procedure and preliminary Asimov
sensitivity described by the analyst, and inserts the four supporting
figures added to `figures/` (`Kinematic_tagging_tech` was already in the
note from v0.3; `MC_fitVars_2d`, `pyhf_config` and `pyhf_fit_correlation`
are new).

Added:
- Sec. 8 (Templates): a new table of reconstructed event counts across all
  fourteen truth categories, Run 1 + Run 2 combined, $e$ and $\mu$ channels,
  supplementing the two existing, narrower Sec. 4 reference points.
- Sec. 8 (Fit observables): the `MC_fitVars_2d` figure (motivating the
  two-dimensional fit directly) and the exact nominal binning, prune
  threshold ($10$) and merge threshold ($5$) used to build the pyhf
  templates, replacing two `InProgress` placeholders with `CODE_FACT`.
- Sec. 8 (Modifiers): the `pyhf_config` figure, showing the actual
  channel/sample/modifier configuration of the workspace behind the
  sensitivity result.
- Sec. 8 (Fit validation) and Sec. 11 (renamed content, was a one-paragraph
  placeholder): the Asimov-sensitivity method, a per-channel uncertainty
  breakdown table (data statistics, $D^{*}\tau\nu$/$D^{**}\tau\nu$ norm.
  sys., continuum norm. sys., MC statistics), the `pyhf_fit_correlation`
  figure, and the $e$+$\mu$ inverse-variance combination ($\approx 12.2\%$),
  replacing the unsourced $\sim 12\%$ placeholder flagged in PR #2 review.
- Abstract: a preliminary combined sensitivity statement ($\approx 12\%$),
  replacing part of the previous "to be completed" TBD.
- Appendix (fit): a note that the `Toys_pipeline` workspace pair behind the
  sensitivity result is not present in this repository checkout; closed the
  Asimov-correlation-matrix TBD by cross-referencing the new Sec. 11 figure.

Discrepancies found while verifying the analyst's description against the
analysis repository, flagged directly to the analyst and then clarified
(both in Sec. 8/Sec. 11, superseding the initial write-up):
- The intended template construction uses signal-enriched MC for
  $D\tau\nu$/$D^{*}\tau\nu$/$D^{**}\tau\nu$ and generic MC for every other
  category, but the specific calls saved in
  `Notebooks/3_fitting_cabinetry_2d_SR.ipynb` did not read as matching this
  (a mixed dictionary exists but is commented out; the $e$-channel call
  additionally excludes $D^{*}\tau\nu$/$D^{**}\tau\nu$ entirely). Per the
  analyst, this is because the notebook was edited after the sensitivity was
  produced, for separate $e$-channel-only tests; the $\mu$-channel cell is
  unchanged and is representative, and the extra $e$-channel exclusion
  should be disregarded. Not a concern for the reported numbers.
- The `pyhf_config` figure shows four generic-$B\bar{B}$ categories
  (`bkg_combinatorial`, `bkg_fakeL`, `bkg_fakeTracks`,
  `bkg_hadronicB_secondaryL`) with only a `staterror` modifier and no
  normalisation modifier at all. Per the analyst, this is deliberate:
  background studies for these categories are ongoing and no systematic
  uncertainty is yet available to encode; `bkg_combinatorial` and
  `bkg_hadronicB_secondaryL` are expected to get `normsys` modifiers once
  the generic-$B\bar{B}$ reweighting of Sec. 7 is complete.

## Version 0.3 (draft) — unreleased

Responds to review comments on PR #2 (a mix of an automated reviewer and the
analyst's own replies) and inserts previously-unused figures from
`figures/`.

Corrected, from review:
- Sec. 1: the claim that the FEI-tagged and inclusively-tagged samples are
  statistically independent was wrong and is corrected: the FEI sample is
  closer to a small subset of the inclusive one, with a small but nonzero
  overlap, per the analyst's own clarification.
- Sec. 2: the three signal-enriched samples do not all share one B-charge
  combination; only the D and D* samples are B0-B0bar-only, the D** sample
  is both B0-B0bar and B+B-, per the analyst's clarification. Also
  identified a currently active (not only prospective) overlap between the
  generic-MC events used for BDT training and those used to build the fit
  templates, for the bkg_continuum and bkg_combinatorial classes
  specifically, where roughly 68% of each class's reconstructed pool is
  used for training from the same production that also feeds the templates.
  A follow-up exchange refined this: the training notebook draws generic MC
  from Run 1 only, while the fit-template notebook combines Run 1 and Run 2,
  so the 68% figure (which uses the Run-1-only pool as its denominator)
  overstates the true overlap against the larger, actual template-building
  pool -- the true fraction cannot yet be stated because no Run 2
  reconstructed count exists in the repository (new TBD). Per the analyst,
  the more fundamental question is separate from the overlap fraction
  itself: if the classifier's inputs/output are only weakly correlated with
  the fit observables (missing mass squared, the momentum-sum variable)
  within a truth category, in-sample selection would not measurably bias
  the template shape even at high overlap -- a plausible but not yet
  demonstrated argument, tied to the existing classifier-diagnostics TBD in
  Appendix (classifier).
- Sec. 8: removed an incorrect statistical justification for the shared
  per-channel MC-statistical-uncertainty parameter (that same-production
  truth categories have correlated bin fluctuations -- they do not; if
  anything, conditioning on a fixed bin total induces anticorrelation).
  Replaced with the correct justification: it is a lite Beeston-Barlow
  approximation, justified by large per-sample statistics and a smaller
  nuisance-parameter count, independent of whether samples share a
  production.
- Sec. 1: the two external-figure provenance blocks used a status
  (`EXTERNAL`) outside the five allowed values; changed to
  `VALIDATED_RESULT` (the sourced HFLAV figure) and `PLANNED` (the
  unsourced one).
- Appendix (open items): two occurrences where the marker names
  `AnalysisTBD`/`InProgress` were mentioned in prose, rather than invoked as
  actual open items, were inflating the generated count; rendered without
  the invoking braces so they are no longer matched by the count, and the
  table/total corrected accordingly (87, was reported as 83 then 84 with
  the inflation, then 86, see above).
- AGENTS.md, README.md, Sec. 3 (provenance comment): removed the remaining
  references to an `external-code` submodule and a submodule-mediated
  `docs/ANALYSIS_CONTEXT.md`. A reviewer had flagged that neither exists at
  the pinned commit; the analyst confirmed the submodule setup was removed
  deliberately (it existed only to let an earlier tool edit both
  repositories at once, and that tool is now a PR-comment reviewer only),
  so the stale setup instructions and source-hierarchy references are
  corrected to describe the analysis repository as referenced by commit SHA
  only, not vendored in.

Figures inserted (all previously present in `figures/` but not yet used in
the note; each carries a new TBD to confirm run/channel/producing notebook
where that could not be recovered from the image alone):
- Sec. 1: the tagging-topology schematic (hadronic FEI / semileptonic FEI /
  inclusive), as the event-topology figure.
- Sec. 4: a preliminary truth-category composition pie chart in the D-mass
  signal region at the nominal working point.
- Appendix (classifier): the LightGBM feature-importance (gain) ranking for
  the 17 training variables.
- Appendix (fit): four one-dimensional MC composition plots (missing-mass
  squared and the momentum-sum fit variable, in signal- and
  normalisation-enhanced regions), showing the overlapping-shape difficulty
  directly.
- Sec. 10 (new "Preliminary control-region comparisons" subsection): six
  prefit data/MC comparisons in the q^2 sideband and D-mass sideband
  control regions, including a with/without-BDT comparison showing the
  classifier's effect on data/MC agreement in the D-mass sideband.

## Version 0.2 (draft) — unreleased

Pinned analysis commit: `ad2f2ec` ("add comments in utilities.py"), moved
forward from `dd520a5`.

This update closes or narrows a large fraction of the open items recorded
against `dd520a5`, from analyst answers cross-checked against the analysis
repository at the new pinned commit. Affected sections: 1, 2, 3, 4, 5, 6, 7,
8, 9, 11, and the appendices on selections, categories and the classifier.
Section 7 in particular required a substantive rewrite rather than a
narrowing: the `BBbkg_weights/` results it described (eight
single-run-period fits, several under a superseded `poisson-2d` objective
name) no longer exist in the repository and have been replaced by six
regenerated `run1+run2` fits with MINOS enabled. See the Open Items appendix
for the updated open-item count (83, up from 80 -- several TBDs were
narrowed to a stated plan and reclassified as in-progress, and the BBbar
rewrite added new, more specific open items even as it closed others).

Added or closed:
- Section 1: physics motivation for R(D)/R(D*), why R(D) is more sensitive
  than R(D*) to charged-Higgs-like couplings, and why inclusive tagging is
  complementary to (not a refinement of) the existing FEI-based
  measurements. Two external ICHEP-2026-preliminary status figures added,
  with provenance recorded from their embedded PDF metadata.
- Section 2: the three signal-enriched MC samples (D tau nu, D* tau nu,
  eight D** tau nu modes) and their role in template building versus BDT
  training; the generic/signal-enriched MC luminosity-scaling relationship;
  a preliminary Run 1/Run 2 luminosity figure; the sample-overlap risk that
  arises once signal-enriched MC is used for both BDT training and its own
  fit template.
- Section 3: motivation for the hadron- and lepton-identification working
  points (Belle II PID convention, not a scan); the electron and muon
  momentum thresholds; the nominal best-candidate method (`vtx`) and the
  resulting multiplicity of 1; confirmed the p_lepton<4 omission from the
  BBbar tuning region is intentional and small in effect. Table 1's
  Motivation column removed in favour of the narrative above it, per
  request.
- Section 4: resolved the merged-D**/gap-mode template configuration; the
  distinction between the two placeholder catch-all categories (expected
  empty) and bkg_fakeTracks (populated, excluded pending a fit treatment);
  a preliminary BDT-class sample-size reference point, flagging a run-period
  inconsistency between the signal-enriched and generic-MC input globs found
  while checking it.
- Section 5: BDT training-class sizes and the training_weight=1 scheme; v3
  confirmed nominal; history of the hyperparameter tuning and the tuner's
  current binary-only limitation.
- Section 6: the correction tables are now version-controlled in the
  repository (MC16_sys_tables/); disposition of pi0_eff50_corr.csv (MC15rd,
  testing only) and the unused slow_pi0/ folder;
  create_naive_data_mc_correction kept deliberately for now; form-factor and
  tracking-efficiency corrections deferred as minor; a concrete proposal for
  extending the branching-fraction correction beyond the generic-BBbar
  families, which requires a new generator-level branch identifying the
  companion-B decay mode for every event.
- Section 7: rewritten against the six regenerated run1+run2 BBbar-weight
  fits with MINOS enabled. kinematic-2d (no ROE term) adopted as nominal;
  MINOS found to give a usable width for three of five family weights but
  not to resolve the persistent 2-body/4-body pinning.
- Section 8: the planned 2D MC histogram and binning-in-utilities.py items;
  the R(D)-as-POI question deferred with a proposed intermediate step; a
  partial MINOS-based width for the generic-BBbar normsys (three of five
  families); the MC-statistical-uncertainty sharing scheme confirmed as
  intended for same-production templates, with the signal-enriched-MC case
  flagged as an unquantified approximation.
- Section 9: confirmed the fake-D normalisation is no longer a systematic
  (determined in situ by the sideband channel); updated the BBbar
  eigen-systematic obstacle with the regenerated fit's HESSE/MINOS
  discrepancy and covariance condition number.
- Section 11: recorded the analyst's preliminary ~12% sensitivity figure as
  indicative, pending the Asimov study of Section 8.

Also added, from cross-checking a sibling Belle II analysis note supplied as
an organisational reference (the hadronic-FEI R(D*)/R(D) measurement,
BELLE2-NOTE-PH-2024-056) -- used only for methodological context, per
AGENTS.md; no number, selection or conclusion from it is an input to this
analysis:
- Section 6: cited the HAMMER form-factor parameterisations (BLPRXP for
  B -> D(*) l/tau nu, BLR for B -> D** l/tau nu) that sibling note uses, as an
  external example to weigh when this analysis makes its own form-factor
  decision; noted its GenMCTagTool-based approach to generator-level
  hadronic-B decay-mode tagging as a possible reusable precedent for the
  companion-B branching-fraction correction proposed in the same section.
- Section 4: noted, as external context only, that the same sibling note
  (and another Belle II analysis it cites) independently found its own
  gap-mode yield substantially below the generic-MC expectation -- different
  final state, not evidence about this analysis, but relevant precedent
  should the same pattern appear here.
- Section 9: cross-checked the completeness of this note's systematics
  category list against that note's, and noted its bootstrap-resampling
  method for the MC-statistics systematic as a candidate for this analysis's
  own toy machinery.

Further cross-checked against four more sibling Belle II reference notes
recovered from this repository's own git history (docs/B2N_*.pdf, not
tracked in git per .gitignore) -- again organisational/methodological
context only, no numbers imported:
- Section 3: added a plot-layout template (efficiency/fake-rate vs. cut
  value, per particle species) for the planned PID working-point plots, from
  the inclusive B -> Xu l nu / |Vub| note; added a three-step ROE-mask
  optimisation template (FOM scan, data/MC tie-break, robustness re-check)
  for if the mask is ever re-optimised, from the B -> tau nu note.
- Section 5: added a two-stage BDT-input/fit-variable data-MC-agreement
  check (pre-training input check, post-selection fit-variable check in a
  sideband) from the semileptonic-tag R(D)/R(D*) note; added an alternative
  to the planned classifier working-point optimisation -- building
  decorrelation from the fit variables into the training objective itself,
  rather than checking it afterward -- from the B -> tau nu note.
- Section 7: cited the B -> K(*) nu nu-bar note's response to a
  shape-degenerate background grouping (external/PDG constraint per group,
  rather than continued in-situ fitting) as a concrete precedent for one of
  the three explanations in the degeneracy discussion; cited its
  independent-validation experience (needed one relaxed normalisation to
  reach acceptable closure) as context for interpreting an imperfect
  validation result here.
- Section 8: cited the semileptonic-tag R(D)/R(D*) note's stated reasons for
  moving from per-bin-per-template to per-bin ("lite Beeston-Barlow")
  MC-statistical nuisance parameters as independent support for this
  analysis's existing per-channel \texttt{staterror} choice; added a
  concrete toy/pull/linearity-check template (toy count, pull definition,
  linearity-scan range, tornado plot) drawn from several sibling notes'
  fit-validation sections.
- Appendix (fit): added a modifier-taxonomy table structure (type,
  constraint, region, sidedness) as a template for the still-required
  complete fit-parameter table.

## Version 0.1 (draft) — unreleased

Pinned analysis commit: `dd520a5` ("start tracking gitignore").

First structured draft. The note previously consisted of the unmodified
Belle II note template.

Added:
- Figure 1, the analysis flow, and the two ordering constraints it makes
  explicit: the classifier is trained after the offline selection, and the
  generic-BBbar weights are derived in a classifier-defined region.
- Appendix: Open Items, consolidating the 80 markers by section and by what
  would close each, with the artifacts ranked by how much they unblock.
- A region-nomenclature table. Three different selections had been called
  "the BDT sideband"; two are in active use for different purposes and the
  third matches neither and is marked superseded.
- scripts/check_build.py, which validates its own patterns against the log
  before reporting a count.
- Sections 7 and 9 no longer cite the BBbar diagnostic scripts as if they were
  part of the analysis: they were held back from the analysis-repo PR and live
  on a separate branch, unvalidated and never run on real ntuples. The note
  now says so rather than pointing at paths that do not exist at the pinned
  commit.
- Section 7.6 now poses the generic-BBbar problem as a three-way question,
  not two-way: bounds too tight, families degenerate, or a data-preferred
  weight outside the physical range. The last mimics a flat direction in the
  deviance and calls for the opposite response, so no merging decision should
  be made before the profile scan distinguishes them.
- Section 7.6 (Constraining power of the tuning region): all eight stored
  BBbar fits sit on a parameter bound, always on an unmeasured n-body weight
  and never on the measured-hadronic weight, with unmeasured-family
  correlations of 0.64-0.93. Argues that the tuning region cannot separate
  the unmeasured families, and marks the scan that would confirm it.
- Section 8 (Signal Extraction), documenting the generated workspace and the
  decision to constrain rather than float the generic-BBbar normalisations.
- Section 3 records two reconstruction findings raised while writing that
  narrative. The electron momentum cut is applied before the bremsstrahlung
  correction deliberately, to keep every candidate inside the coverage of the
  PID tables, which the performance group produces without brems correction;
  the note now gives that justification rather than the diagnostic one. And
  the tight ROE track mask mis-parses: basf2 binds "and" more tightly than
  "or", so the acceptance and pValue requirements apply only to the lowest-pT
  branch. Fixing it requires reprocessing and invalidates ROE-derived results.
- Section 3 gains narrative for every selection that previously appeared only
  in the cut table: track quality, hadron and lepton identification,
  bremsstrahlung recovery, the vertex fits, the D* veto photon requirements,
  the three-stage ROE mask construction, and the tag-side requirements. The
  table is unchanged in scope and remains the literal code reference.
- Section 3 (Event Reconstruction), drafted from
  `Recon_scripts/2_Reconstruction.py`, with a complete cut-to-code table.
- Section 4 (Truth Classification), drafted from
  `utilities.classify_mc_dict()`, including an explicit exclusivity and
  exhaustiveness discussion.
- Skeletons with stable labels for Sections 1, 2, 5–12 and four appendices.
- Result-status macros `\AnalysisTBD`, `\PreliminaryResult`, `\Superseded`,
  `\InProgress`.
- The provenance convention and `scripts/check_provenance.py`.
- Sections 5 (MVA) and 10 (Validation and box opening) drafted, then Section 5
  and the appendices filled from the stored artifacts: the LightGBM
  hyper-parameters and training schedule, the four target-class definitions,
  the recorded train/validation metrics for the three stored models, and the
  anatomy of the generated pyhf workspaces in Fit_toys/.
- Recorded that the stored workspaces are superseded: they are single-channel,
  constrain fake-D at +-5% where the current generator floats it, fix the
  continuum normalisation, and contain no generic-BBbar templates at all.
- Corrected a misidentified state: PDG 10431 is D_s0*(2317)+, not D_s1(2536).
  The four branching-fraction corrections apply to D_s0*(2317) modes and
  reduce the generator rates by factors of 7 to 19.
- Recorded two decisions: the [-5,5] normalisation bounds are deliberate,
  to let the minimiser traverse the negative region so the reported minimum
  is global rather than boundary-pushed; and the continuum constraint is
  one-sided +15%/-0%, superseding the symmetric value in earlier docs.
- Sections 2 and 6 written out in full. Section 2 covers the data and MC
  samples, the three distinct basf2 release roles, the ntuple and offline
  sample naming, and the event-weight chain. Section 6 separates corrections
  that are applied, applied only in validation plots, implemented but never
  called, and not implemented at all, with a table that lists the
  "not applied" cases deliberately.

Changed:
- Corrected the LaTeX build reporting. A hand-rolled grep for overfull boxes
  had a double-escaped pattern that matched nothing, so several commits
  reported a clean build that was not clean. The true count at the time was
  15 boxes, worst 130pt. All are now fixed and the check is a script that
  fails loudly if its patterns stop matching.
- `note.tex` now typesets `body.tex`, not the template's `instructions.tex`.
- `AGENTS.md`: source hierarchy no longer refers to a manifest or results
  registry (see the Provenance section for what replaced them); the
  "preserve the inclusive B decay rate" safeguard was removed as unphysical
  for this analysis.
- `docs/ANALYSIS_CONTEXT.md` removed; the analysis repository's copy, reached
  through the submodule, is the single source.

Removed:
- Journal drivers and template scaffolding not used by a B2Note
  (`prd.tex`, `prl.tex`, `jhep.tex`, `epjc.tex`, `draft.tex`, `pacs.tex`,
  `svjour.cls`, `svepj.clo`, `jheppub.sty`, `JHEP.bst`, `wordcount.*`,
  `create_paper`, `addref`, template fork screenshots, Jupyter checkpoints).

Overleaf helpers (`update`, `connect_overleaf`, `sync_from_overleaf`) are
retained.
