import argparse
from core.simulation import (
    run_simulation,
    plot_results,
    generate_2d_field,
    export_to_csv,
)

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--mode", choices=["single", "sweep", "heatmap", "optimize"], required=True)
    parser.add_argument("--current", type=float, default=10)
    parser.add_argument("--radius", type=float, default=0.1)
    parser.add_argument("--export", action="store_true")

    args = parser.parse_args()

    if args.mode == "single":
        z, B = run_simulation(args.current, args.radius)
        plot_results(z, B, "Single_Run")

        if args.export:
            export_to_csv(z, B)

    elif args.mode == "sweep":
        for I in [5, 10, 20]:
            z, B = run_simulation(I, args.radius)
            plot_results(z, B, f"Sweep_I_{I}")

    elif args.mode == "heatmap":
        generate_2d_field(args.current, args.radius)

    elif args.mode == "optimize":
        from core.optimization import grid_search
        best_params, score = grid_search()
        print("Best Parameters:", best_params)
        print("Max Field:", score)

if __name__ == "__main__":
    main()