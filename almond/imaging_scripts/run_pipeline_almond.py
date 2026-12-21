# ALMOND (7m+TP; HCN, HCO+, CS; 25 galaxies) version of run_pipeline_phangs-alma.py
# for the current GitHub pipeline (Python 3.12, CASA >= 6.7.3); see README_almond.md
# for the data.
import os
import sys

from casatasks import casalog

# The ALMA analysis_scripts folder (analysisUtils.py, almahelpers_localcopy.py, ...)
# must be on the Python path: phangsPipeline imports almahelpers_localcopy and
# analysisUtils at start-up. Set it once in the shell, e.g.
#   export ANALYSIS_SCRIPTS=/path/to/analysis_scripts
# or replace the default below.
au_path = os.environ.get("ANALYSIS_SCRIPTS", "")
if not os.path.isfile(os.path.join(au_path, "almahelpers_localcopy.py")):
    sys.exit(
        "analysis_scripts not found (ANALYSIS_SCRIPTS=%r). Set ANALYSIS_SCRIPTS to the folder "
        "that contains analysisUtils.py and almahelpers_localcopy.py." % au_path
    )
sys.path.append(au_path)

import phangsPipeline as ppl
from phangsPipeline.check_imports import is_casa_installed

casa_enabled = is_casa_installed()

# Step timing (tools/timing.py): one line per step, target, config and product in
# bookkeeping/timing/<project>.csv of this repository (see tools/README.md).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from timing import STEPS, StepTimer, log_run, products_for, select_product, split_per_target  # noqa: E402

timer = StepTimer.for_script(__file__)

# YOU SHOULD EDIT THINGS BELOW THIS #

# Path to your master key
master_key_file = "/nfs/home/lneumann/reduction/alma_data_reduction/imaging/almond/imaging_scripts/keys/master_key.txt"

# Steps to run
do_singledish = False  # ALMOND: run the PHANGS TP pipeline on the tp entries of ms_file_key
do_staging = True
do_imaging = True
do_postprocess = True
do_derived = False
do_release = False

# Targets to process
targets = [
    # "ngc0628",  # all lines done
    "ngc1097",
    "ngc1365",
    "ngc1385",
    "ngc1511",
    "ngc1546",
    "ngc1566",
    # "ngc1672",  # all lines done
    "ngc1792",
    "ngc2566",
    "ngc2903",
    "ngc2997",
    "ngc3059",
    "ngc3521",
    "ngc3621",
    "ngc4303",
    "ngc4321",
    "ngc4535",
    "ngc4536",
    "ngc4569",
    "ngc4826",
    "ngc5248",
    "ngc5643",
    "ngc6300",
    "ngc7496",
]

line_products = [
    "hcn10",
    # "hcop10",
    # "cs21",
    # "hnco43",
    # "sio21",
    # "h13cn10",
    # "h13cop10",
    # "cch10",
    # "so32",
    # "h40alpha",
]
interf_configs = [
    "7m",
]
feather_configs = [
    "7m+tp",
]

# Continuum product 'cont' (config_definitions.txt). Set no_cont_imaging = False to stage, image
# and post-process it; the single-dish, derived and release steps never use it.
no_cont = True  # single-dish, derived and release handlers
no_cont_imaging = True  # staging, imaging and post-processing handlers

imaging_method = "tclean"

# Switches for derived products
do_convolve = True
do_noise = True
do_strictmask = True
do_broadmask = True
do_moments = True
do_secondary = True

# new DR5 routines (shuffling and flat maps)
do_vfield = False  # creates a velocity field for shuffling
do_shuffling = False  # ALMOND: set True once CO(2-1) vfields are in vfield_root
do_flatmask = False  # needs vfields; also uncomment flat moments in derived_key
do_flatmaps = False  # requires flat masks

# You should not need to edit below here

# Command-line options (used by tools/run_parallel.py to give each process its own targets).
# Without options the lists above apply. Example:
#   python run_pipeline_almond.py --targets ngc1097 ngc1365 --log-suffix p1
#   python run_pipeline_almond.py --targets ngc3059 --steps staging imaging postprocess --products hcn10
#   python run_pipeline_almond.py --targets ngc1672 --steps staging imaging postprocess --cont-only
import argparse  # noqa: E402

_cli = argparse.ArgumentParser(description="PHANGS pipeline run for ALMOND; options override the lists at the top.")
_cli.add_argument("--targets", nargs="+", help="only these targets (default: targets list above)")
_cli.add_argument("--configs", nargs="+", help="interferometric configs (default: interf_configs above)")
_cli.add_argument("--feather-configs", nargs="+", help="feather configs (default: feather_configs above)")
_cli.add_argument("--products", nargs="+", help="line products (default: line_products above)")
_cont = _cli.add_mutually_exclusive_group()
_cont.add_argument("--with-cont", action="store_true",
                   help="also stage, image and post-process the continuum (cont_product in the keys)")
_cont.add_argument("--cont-only", action="store_true",
                   help="only the continuum, no lines (staging, imaging, post-processing)")
_cli.add_argument("--log-suffix", default="", help=argparse.SUPPRESS)  # passed by tools/run_parallel.py; not used
_STEPS = ["singledish", "staging", "imaging", "postprocess", "derived", "release"]
_cli.add_argument("--steps", nargs="+", choices=_STEPS,
                  help="run only these steps, overriding the do_* flags above (e.g. --steps staging imaging)")
_args = _cli.parse_args()
if _args.steps:
    do_singledish, do_staging, do_imaging, do_postprocess, do_derived, do_release = (
        s in _args.steps for s in _STEPS)
targets = _args.targets or targets
interf_configs = _args.configs or interf_configs
feather_configs = _args.feather_configs or feather_configs
line_products = _args.products or line_products
if _args.with_cont or _args.cont_only:
    no_cont_imaging = False
if _args.cont_only:
    line_products = []  # handlers below get set_no_line_products(True)

# Copy all output to logs/<time>_<targets>_<configs>_<steps>[_<lines>][_nocont].log
# (not when started by tools/run_parallel.py, which writes that log itself)
log_run(__file__, targets=targets, configs=interf_configs, steps=[s for s in STEPS if globals()["do_" + s]],
        products=["cont"] if _args.cont_only else _args.products, no_cont=no_cont_imaging)

# Setup logger
ppl.setup_logger(level="DEBUG", logfile=None)
casalog.filter("INFO")
casalog.showconsole(True)

# Initialize the KeyHandler, which reads the master key and the files linked in the
# master key.
key_handler = ppl.KeyHandler(master_key=master_key_file)

# Stop on target names that the keys do not know (a typo would otherwise be skipped silently).
_unknown = sorted(set(targets) - set(key_handler.get_targets()))
if _unknown:
    sys.exit("Targets not in the keys: %s" % ", ".join(_unknown))

# Initialise other handlers
sd_handler = None
uv_handler = None
im_handler = None
pp_handler = None
derived_handler = None
release_handler = None

if casa_enabled:
    if do_singledish:
        sd_handler = ppl.SingleDishHandler(key_handler=key_handler)
        sd_handler.set_targets(only=targets)
        sd_handler.set_line_products(only=line_products)
        sd_handler.set_no_cont_products(no_cont)
    if do_staging:
        uv_handler = ppl.VisHandler(key_handler=key_handler)
        uv_handler.set_targets(only=targets)
        uv_handler.set_interf_configs(only=interf_configs)
        uv_handler.set_line_products(only=line_products)
        uv_handler.set_no_cont_products(no_cont_imaging)
        uv_handler.set_no_line_products(not line_products)
    if do_imaging:
        im_handler = ppl.ImagingHandler(key_handler=key_handler)
        im_handler.set_targets(only=targets)
        im_handler.set_interf_configs(only=interf_configs)
        im_handler.set_line_products(only=line_products)
        im_handler.set_no_cont_products(no_cont_imaging)
        im_handler.set_no_line_products(not line_products)
    if do_postprocess:
        pp_handler = ppl.PostProcessHandler(key_handler=key_handler)
        pp_handler.set_targets(only=targets)
        pp_handler.set_interf_configs(only=interf_configs)
        pp_handler.set_line_products(only=line_products)
        pp_handler.set_feather_configs(only=feather_configs)
        pp_handler.set_no_cont_products(no_cont_imaging)
        pp_handler.set_no_line_products(not line_products)
if do_derived:
    derived_handler = ppl.DerivedHandler(key_handler=key_handler)
    derived_handler.set_targets(only=targets)
    derived_handler.set_interf_configs(only=interf_configs)
    derived_handler.set_feather_configs(only=feather_configs)
    derived_handler.set_line_products(only=line_products)
    derived_handler.set_no_cont_products(no_cont)
if do_release:
    release_handler = ppl.ReleaseHandler(key_handler=key_handler)
    release_handler.set_targets(only=targets)
    release_handler.set_interf_configs(only=interf_configs)
    release_handler.set_feather_configs(only=feather_configs)
    release_handler.set_line_products(only=line_products)
    release_handler.set_no_cont_products(no_cont)

# Run things
key_handler.make_missing_directories(
    imaging=do_staging,
    postprocess=do_postprocess,
    derived=do_derived,
    release=do_release,
)

# Steps run one target (and config / product) at a time, so that each gets its own timing
# line. With linear mosaics in the keys, all targets run in one call (target 'all').
step_targets = targets if split_per_target(key_handler) else [None]


def select_target(handler, target):
    handler.set_targets(only=[target] if target else targets)

if casa_enabled:
    ##############################################################################
    # Run singledish pipeline
    ##############################################################################
    # Run TP data through the pipeline, from calibration to imaging.

    if do_singledish:
        # overwrite=False: skip targets whose TP cubes already exist (TP is slow)
        for target in step_targets:
            select_target(sd_handler, target)
            with timer.step("singledish", target=target or "all"):
                sd_handler.loop_singledish(do_all=True, overwrite=False)

    ##############################################################################
    # Run staging
    ##############################################################################

    # "Stage" the visibility data. This involves copying the original
    # calibrated measurement set, continuum subtracting (if requested),
    # extraction of requested lines and continuum data, regridding and
    # concatenation into a single measurement set. The overwrite=True flag
    # is needed to ensure that previous runs can be overwritten.

    if do_staging:
        for target in step_targets:
            for config in interf_configs:
                select_target(uv_handler, target)
                uv_handler.set_interf_configs(only=[config])
                with timer.step("staging", target=target or "all", config=config):
                    uv_handler.loop_stage_uvdata(
                        do_copy=True,
                        do_contsub=True,
                        do_extract_line=False,
                        do_extract_cont=False,
                        require_full_line_coverage=True,
                        do_remove_staging=False,
                        overwrite=True,
                    )

                    uv_handler.loop_stage_uvdata(
                        do_copy=False,
                        do_contsub=False,
                        do_extract_line=True,
                        do_extract_cont=False,
                        require_full_line_coverage=True,
                        do_remove_staging=False,
                        overwrite=True,
                    )

                    uv_handler.loop_stage_uvdata(
                        do_copy=False,
                        do_contsub=False,
                        do_extract_line=False,
                        do_extract_cont=True,
                        require_full_line_coverage=True,
                        do_remove_staging=False,
                        overwrite=True,
                    )

                    uv_handler.loop_stage_uvdata(
                        do_copy=False,
                        do_contsub=False,
                        do_extract_line=False,
                        do_extract_cont=False,
                        require_full_line_coverage=True,
                        do_remove_staging=True,
                        overwrite=True,
                    )

    ##############################################################################
    # Step through imaging
    ##############################################################################

    # Image the concatenated, regridded visibility data. The full loop
    # involves applying any user-supplied clean mask, multiscale imaging,
    # mask generation for the single scale clean, and single scale
    # clean. The individual parts can be turned on or off with flags to
    # the imaging loop call but this call does everything.

    if do_imaging:
        high_snr = 4.0
        low_snr = 2.0
        absolute = True

        convergence_fracflux = 0.01
        singlescale_threshold_value = 1

        for target in step_targets:
            for config in interf_configs:
                for product, is_cont in products_for(key_handler, line_products, no_cont_imaging):
                    select_target(im_handler, target)
                    im_handler.set_interf_configs(only=[config])
                    select_product(im_handler, product, is_cont)
                    with timer.step("imaging", target=target or "all", config=config, product=product):
                        im_handler.loop_imaging(
                            imaging_method=imaging_method,
                            do_dirty_image=True,
                            do_revert_to_dirty=True,
                            do_read_clean_mask=True,  # PHANGS CO(2-1) 7m+TP mask from cleanmask_key (as in A. Barnes' ALMOND run)
                            do_multiscale_clean=True,
                            do_revert_to_multiscale=True,
                            do_singlescale_mask=False,  # use the CO mask, as for the other dense-gas projects
                            singlescale_mask_absolute=absolute,
                            singlescale_mask_high_snr=high_snr,
                            singlescale_mask_low_snr=low_snr,
                            do_singlescale_clean=True,
                            do_revert_to_singlescale=True,
                            convergence_fracflux=convergence_fracflux,
                            singlescale_threshold_value=singlescale_threshold_value,
                            do_export_to_fits=True,
                            export_dirty=False,
                            export_multiscale=False,
                            overwrite=True,
                        )

    ##############################################################################
    # Step through postprocessing
    ##############################################################################

    # Postprocess the data in CASA after imaging. This involves primary
    # beam correction, linear mosaicking, feathering, conversion to Kelvin
    # units, and some downsampling to save space.

    if do_postprocess:
        for target in step_targets:
            for product, is_cont in products_for(key_handler, line_products, no_cont_imaging):
                select_target(pp_handler, target)
                select_product(pp_handler, product, is_cont)
                with timer.step("postprocess", target=target or "all", config="all", product=product):
                    pp_handler.loop_postprocess(
                        do_prep=True,
                        do_feather=True,
                        feather_before_mosaic=True,
                        do_mosaic=True,
                        do_cleanup=True,
                        imaging_method=imaging_method,
                    )

##############################################################################
# Step through derived product creation
##############################################################################

# Run the calculations requested by the user. The steps are annotated
# here, but in general, do not change anything below this line. Just
# use the flags above to steer the calculation.
# 1) Convolve the post-processed data products to the various angular and
# physical resolutions specified in the keys.
# 2) Estimate the noise from the signal-free regions of the data to
# produce a three-dimensional noise model for each cube.
# 3) Construct "strict masks" for each cube at each resolution.
# 4) Combine the strict masks across all linked resolutions to form
# "broad masks" that have high completeness.
# 5) Apply the masks and use the cubes and noise models to produce moment
# maps with associated uncertainty.
# 6) Run a second round of moment calculations. This enables calculation
# of moments that depend on other, earlier moment map calculations
# 7) Create velocity field. This creates a combined velocity field from
# a list of derived mom1 maps.
# 8) Create shuffled cubes. This shuffles the processed and derived cubes
# by a velocity offset defined by an input velocity field.
# 9) Construct flat masks. This combines the existing signal masks
# with a velocity slab based on a input velocity field and velocity
# window.
# 10) Produce flat moment-0 maps. This uses the flat masks to create
# moment-0 maps.

if do_derived:
    for target in step_targets:
        select_target(derived_handler, target)
        with timer.step("derived", target=target or "all", config="all", product="all"):
            derived_handler.loop_derive_products(
                do_convolve=do_convolve,
                do_noise=do_noise,
                do_strictmask=do_strictmask,
                do_broadmask=do_broadmask,
                do_moments=do_moments,
                do_secondary=do_secondary,
                do_vfield=do_vfield,
                do_shuffling=do_shuffling,
                do_flatmask=do_flatmask,
                do_flatmaps=do_flatmaps,
                overwrite=True,
            )

if do_release:
    for target in step_targets:
        select_target(release_handler, target)
        with timer.step("release", target=target or "all", config="all", product="all"):
            release_handler.loop_build_release()

print("Complete!")
