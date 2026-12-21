"""Train on separate simulated arms and score fresh primary-only trajectories."""
import argparse
import json
from pathlib import Path
import numpy as np
import torch
torch.set_num_threads(1)
from tabpfn import TabPFNClassifier
from tabby_senses.sim import make_episodes, run as simulate
from tabby_senses.detectors import ResidualThreshold, context_sample
from run import dispatch


def first(scores, n):
    alerts = np.asarray(scores).reshape(-1, n, 6) >= .5
    return np.where(alerts.any(0), 5 + 4 * alerts.argmax(0), None).tolist()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=917)
    args = parser.parse_args()
    if args.seed == 100:
        parser.error('Seed 100 is reserved for training')
    train = simulate(make_episodes(24, seed=100), mode='primary', log_rows=True)
    X, y = context_sample(np.concatenate(train.rows), np.concatenate(train.labels), 256, seed=17)
    rule = ResidualThreshold().fit(X, y)
    detector = TabPFNClassifier(device='cpu', N_ensemble_configurations=1, seed=17)
    detector.fit(X, y.astype(int))
    report = dict(seed=args.seed, train_seed=100, context=256, model='TabPFN v1 CPU',
                  arms=10, sensor_interval_s=.4, scenarios={})
    for scenario in ['creep', 'mixed']:
        test = simulate(make_episodes(10, seed=args.seed, scenario=scenario),
                        mode='primary', log_rows=True)
        rows = np.concatenate(test.rows[::4])
        # Each row contains only a trailing history. Labels are used for evaluation only.
        scores = np.concatenate([detector.predict_proba(batch)[:, 1]
                                 for batch in np.array_split(rows, 3)])
        data = {'TabPFN':first(scores,10), 'rule':first(rule.predict_proba(rows),10),
                'truth':first(np.concatenate(test.labels[::4]),10)}
        results = {model:{str(k):dispatch(data, model, k, 1, 10) for k in [1, 2, 4]}
                   for model in ['TabPFN', 'rule']}
        print(scenario, results, flush=True)
        report['scenarios'][scenario] = dict(signals=data, results=results)
    Path('sensor_result.json').write_text(json.dumps(report, indent=2, default=float)+'\n')


if __name__ == '__main__':
    main()
