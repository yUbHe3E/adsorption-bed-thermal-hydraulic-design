# Data dictionary

The supplied CSV tables have a header row, comma-separated fields and decimal points. They serve different purposes and must not be combined into a count of experiments or simulations. Blank cells retain the source meaning of unavailable or inapplicable fields and are not zeros.

## Simulation responses

| Field or field family | Meaning | Unit |
| --- | --- | --- |
| `t05_s`, `t50_s`, `t95_s` | First time the outlet/inlet concentration ratio reaches 0.05, 0.50 or 0.95 | s |
| `mass_transfer_zone_s`, `front_width_s` | Difference between t95 and t05; a temporal front width, not an axial distance | s |
| `normalized_mass_transfer_zone` | Temporal front width divided by t50 | dimensionless |
| `final_outlet_ratio` | Outlet/inlet concentration ratio at the final output time | dimensionless |
| `mean_pressure_drop_Pa` | Mean pressure difference across the computational domain | Pa |
| `mean_bed_pressure_drop_Pa` | Mean pressure difference across the packed-bed section | Pa |
| `peak_temperature_K`, `minimum_temperature_K` | Maximum or minimum computed temperature | K |
| `peak_average_temperature_K` | Maximum spatially averaged temperature | K |
| `peak_temperature_time_s`, `peak_average_temperature_time_s` | Times of the corresponding temperature maxima | s |
| `temperature_margin_K` | Selected temperature ceiling minus the computed peak temperature | K |
| `pressure_reduction_percent` | Pressure reduction relative to the reference under the same parameter scenario | % |
| `delta_T_own_nominal_K` | Peak-temperature change relative to the same design's nominal result | K |

In prediction tables, `observed_*` denotes a direct numerical response, not an additional experiment. `predicted_*` denotes a machine-learning estimate. `lower90_*`, `upper90_*` and `robust_*` refer to the empirical residual-based bounds defined in the article, with units inherited from the named response. They should not be treated as experimental uncertainty intervals.

## Cases and numerical settings

`sample_id`, `run_id`, `confirmed_run_id`, `case` and `id` identify linked records. `split` identifies training, validation or reference use. `design`, `phase` and `scenario` identify design labels, comparison groups and common parameter scenarios. `source_table` identifies a record's source table within the overlapping design pool. `surrogate_selection_order` records candidate selection order, not a new physical variable.

`design_version`, `batch` and `fidelity` describe the design or calculation grouping. `solver_strategy`, `time_max_order`, `max_segregated_iterations`, `relative_tolerance`, `mesh_default_hauto` and `mesh_local_hauto` describe numerical settings. Their `confirmed_*` counterparts describe the direct confirmation calculation. `recovery_attempt` is a numerical restart-strategy identifier.

`t_end_s`, `final_time_s`, `time_list` and `output_dt_s` describe simulation horizons or output times in seconds. `wall_seconds` and `confirmed_wall_seconds` are elapsed computing times, not adsorption times. `maximum_budget_residual_percent` is the recorded numerical conservation residual. `preflight_only` identifies a preflight-only setting where applicable.

`complete_t95` records whether the 95% threshold was reached. `*_right_censored` identifies thresholds not reached in the output horizon. `*_constraint_passed`, `*_bound_passed`, `*_robust_feasible` and `confirmed_nondominated_within_selected` retain the named tests from the study. Numerical acceptance, design feasibility and membership of a finite nondominated set are different properties.

## Digitized outlet curve

File: [digitized_outlet_32.csv](../digitized_outlet_32.csv)

| Column | Meaning | Unit |
| --- | --- | --- |
| `time_s` | Time coordinate of the image-extracted point | s |
| `c_over_c0` | Outlet-to-inlet carbon dioxide concentration ratio | dimensionless |

The table contains 32 points extracted from an experimental figure. These are not the original instrument time series. Small departures from ideal concentration bounds can arise from figure reading; the supplied values should not be silently clipped or treated as additional measurements.

## Cross-validation comparison

File: [methods/cv_model_selection.csv](../methods/cv_model_selection.csv)

| Column | Meaning |
| --- | --- |
| `target` | Response or transformed-response label used in the model comparison |
| `feature_set` | Input representation compared in cross-validation |
| `estimator` | Estimator-family/configuration label |
| `folds` | Number of validation folds per repeat |
| `repeats` | Number of repeated fold partitions |
| `held_out_predictions` | Number of held-out predictions accumulated across repeats |
| `latent_rmse` | Root-mean-square error in the model target's transformed scale |
| `latent_nrmse_sd` | Transformed-scale RMSE normalized by target standard deviation |
| `latent_mae` | Mean absolute error in the transformed scale |
| `latent_r2` | Coefficient of determination in the transformed scale |

The table contains 72 model/feature comparison entries. They are not 72 independent physical cases. Repeated held-out predictions are not additional simulations. Errors on transformed targets are not directly interchangeable with dimensional errors in uptake, time, temperature or pressure.

For interpretation of the response definitions and modelling approach, consult the [article](https://doi.org/10.1016/j.enconman.2026.122454). Detailed data and implementation enquiries can be directed to the corresponding author as described in [DATA_ACCESS.md](../DATA_ACCESS.md).
