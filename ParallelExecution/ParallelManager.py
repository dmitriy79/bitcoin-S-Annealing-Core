from multiprocessing import Pool, cpu_count
from typing import List, Tuple

def simulated_annealing_parallel(starting_points: List[int], 
                               sa_class, 
                               max_iterations: int,
                               processes: int = None) -> List[Tuple[int, float]]:
    if processes is None:
        processes = cpu_count() - 1  # Bir CPU çekirdeği sistem için ayrılsın
    
    with Pool(processes=processes) as pool:
        results = pool.map(
            lambda point: run_sa_instance(point, sa_class, max_iterations), 
            starting_points
        )
    return results

def run_sa_instance(starting_point, sa_class, max_iterations):
    sa_instance = sa_class(starting_point)
    sa_instance.run(max_iterations)
    return sa_instance.key, sa_instance.current_energy
