from pandas import DataFrame, Series, concat
from typing import List, Callable
from multiprocessing import Pool
import numpy as np
import datetime as dt
import time


def _report_progress(job_num, num_jobs, time0, task):
    # Report progress as asynch jobs are completed
    msg = [float(job_num) / num_jobs, (time.time() - time0) / 60.0]
    msg.append(msg[1] * (1 / msg[0] - 1))
    time_stamp = str(dt.datetime.fromtimestamp(time.time()).replace(microsecond=0))

    msg = time_stamp + ' ' + str(round(msg[0] * 100, 2)) + '% ' + task + ' done after ' + \
        str(round(msg[1], 2)) + ' minutes. Remaining ' + str(round(msg[2], 2)) + ' minutes.'

    if job_num < num_jobs:
        print(msg, end="\r")
    else:
        print(msg + '\n')


def _expand_call(kargs):
    func = kargs['func']
    del kargs['func']
    out = func(**kargs)
    return out


def create_df_from_list(results: List) -> DataFrame:
    # Creates dataframe from multiprocessing outputs
    if isinstance(results[0], DataFrame):
        df0 = DataFrame()
    elif isinstance(results[0], Series):
        df0 = Series(dtype='float64')
    else:
        print('empty')
        return results

    for result in results:
        df0 = concat([df0, result], axis=0)

    df0 = df0.sort_index()
    return df0


def horizontal_mp(func: Callable,
                tick_df: DataFrame,
                bars: DataFrame,
                n_jobs: int = 2,
                verbose: bool = True,
                **kargs) -> List[DataFrame]:
    results = []
    jobs = []
    chunks = np.array_split(bars.index.to_numpy(), n_jobs)
    for chunk in chunks:
        start_tick = max(bars.loc[chunk[0],'start_index'] - 200, 0)
        end_tick = bars.loc[chunk[-1], 'end_index']

        job = {'func': func, 'tick_df': tick_df.loc[start_tick: end_tick, :], 'bars': bars.loc[chunk, :]}
        job.update(kargs)
        jobs.append(job)

    print(f'{len(jobs)} jobs used for multiprocessing...')

    pool = Pool(processes=n_jobs)
    outputs = pool.imap_unordered(_expand_call, jobs)
    time0 = time.time()

    # Process asynchronous output, report progress
    for i, out_ in enumerate(outputs):
        results.append(out_)
        if verbose:
            task = func.__name__
            _report_progress(i+1, len(jobs), time0, task)

    pool.close()
    pool.join()
    return results
