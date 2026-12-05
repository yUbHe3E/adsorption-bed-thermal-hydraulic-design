# Thermal–hydraulic design of an adsorption fixed bed

Selected supporting materials for:

**Physics-guided machine learning for thermal–hydraulic design of a non-isothermal adsorption fixed bed**

Peng Zhao, Zeyu Zhou, Hao Yu, Dongxu Ji, Takahiko Miyazaki and Kyaw Thu  
*Energy Conversion and Management* (2026), Article 122454  
[https://doi.org/10.1016/j.enconman.2026.122454](https://doi.org/10.1016/j.enconman.2026.122454)

## About the study

The study examines how bed geometry, packing, feed conditions and wall cooling jointly affect carbon dioxide uptake, adsorption-step productivity, pressure loss and temperature in a fixed bed containing Lewatit VP OC 1065. Coupled transport calculations and physics-guided machine learning are used to investigate the design trade-offs. The article presents the methods, interpretation and scope of the results.

## Repository contents

### Simulation-response tables

| File | Records | Contents |
| --- | ---: | --- |
| [database_60.csv](database_60.csv) | 60 | Breakthrough, temperature, pressure and numerical settings |
| [accepted_44_responses.csv](accepted_44_responses.csv) | 44 | Supplementary response comparisons |
| [independent_12_predictions.csv](independent_12_predictions.csv) | 12 | Direct responses, predictions and empirical bands |
| [selected_20_predictions_and_direct.csv](selected_20_predictions_and_direct.csv) | 20 | Selected-design response comparisons |
| [parameter_stress_20.csv](parameter_stress_20.csv) | 20 | Parameter-comparison responses and numerical settings |
| [nominal_front_90.csv](nominal_front_90.csv) | 90 | Nominal-design response records |
| [paired_joint_32.csv](paired_joint_32.csv) | 32 | Shared-scenario pressure, temperature and breakthrough comparisons |
| [design_matrix.csv](design_matrix.csv) | 61 | Case inventory and output settings |
| [derived_transport_coordinates.csv](derived_transport_coordinates.csv) | 60 | Response and normalized front-width records |

The tables overlap. Their record counts must not be added to obtain a number of independent simulations. Identifiers retain the relationships between records. The [data dictionary](docs/data_dictionary.md) explains the fields and units.

### Auxiliary materials

- [Digitized outlet-curve points](digitized_outlet_32.csv): auxiliary points extracted from an experimental figure, rather than original instrument records.
- [Model-selection summary](methods/cv_model_selection.csv): cross-validation comparison of model and feature families.
- [Table inspection utility](methods/inspect_public_data.py): checks the structure of the supplied tables without fitting a model or running a simulation.

To inspect the supplied tables, run:

```bash
python methods/inspect_public_data.py
```

The utility uses the Python standard library.

## Detailed data and implementation enquiries

Detailed simulation datasets, model parameters and implementation materials may be requested from the corresponding author:

**Hao Yu** — [yuhao@sztu.edu.cn](mailto:yuhao@sztu.edu.cn)

Please describe the materials needed and the intended research use. See [Data access and use](DATA_ACCESS.md) for the request procedure.

## Citation

Please cite the published article in any paper, report, thesis or presentation that uses or builds on this work. Identify the particular supporting material used and distinguish it from any new calculations or measurements.

> Zhao, P., Zhou, Z., Yu, H., Ji, D., Miyazaki, T., & Thu, K. (2026). Physics-guided machine learning for thermal–hydraulic design of a non-isothermal adsorption fixed bed. *Energy Conversion and Management*, 122454. https://doi.org/10.1016/j.enconman.2026.122454

[BibTeX and citation guidance](CITATION.md) · [Machine-readable citation](CITATION.cff)

## Rights and permission

The repository is publicly readable, but is not offered under an open-source or open-data licence. A limited permission to read the documentation and inspect the supporting materials is set out in [LICENSE](LICENSE). Reuse or redistribution of protected research materials beyond that permission requires separate written authorisation from the relevant rights holders. Citation alone does not provide that authorisation.

The article and any third-party material remain subject to their own applicable terms. Statutory exceptions, unprotected facts and independently implemented published methods are not restricted by this notice.
