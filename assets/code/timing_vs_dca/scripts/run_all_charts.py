"""Single entrypoint to regenerate every timing-study and bonus chart cleanly."""

from common_vfinx import load_vfinx_data, run_all_horizons
import generate_method_charts
import generate_main_charts
import generate_case_studies
import generate_story_charts
import generate_bonus_charts


def main():
    generate_method_charts.main()
    data = load_vfinx_data()
    results, irr_data = run_all_horizons(data)
    generate_main_charts.main(data=data, results=results, irr_data=irr_data)
    generate_case_studies.main(data=data)
    generate_story_charts.main(data=data, results=results)
    generate_bonus_charts.main(data=data)
    print('All charts regenerated successfully!')


if __name__ == '__main__':
    main()
