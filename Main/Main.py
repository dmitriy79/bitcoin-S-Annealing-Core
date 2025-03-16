from Core.SimulatedAnnealing import SimulatedAnnealing
from Core.EnergyFunction import energy_function, generate_address
from Core.MoveGenerator import adaptive_move
from Core.TemperatureSchedule import TemperatureSchedule
from Utils.FileIO import checkpoint_save, load_checkpoint
from Utils.Logger import log_iteration
from Configuration.Config import Config
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bitcoin_search.log'),
        logging.StreamHandler()
    ]
)

def main():
    try:
        config = Config()
        
        starting_key = int(config.get('starting_key'), 16)
        max_iterations = config.get('max_iterations')
        initial_temperature = config.get('initial_temperature')
        
        logging.info(f"Configuration loaded:")
        logging.info(f"- Starting key: {hex(starting_key)}")
        logging.info(f"- Max iterations: {max_iterations}")
        logging.info(f"- Initial temperature: {initial_temperature}")
        
        checkpoint = load_checkpoint()
        if checkpoint:
            starting_key, energy, iteration = checkpoint
            logging.info(f"Resuming from checkpoint:")
            logging.info(f"- Iteration: {iteration}")
            logging.info(f"- Current energy: {energy}")
            logging.info(f"- Current key: {hex(starting_key)}")
        else:
            iteration = 0
            
        sa = SimulatedAnnealing(
            initial_key=starting_key,
            energy_function=energy_function,
            move_function=adaptive_move,
            temp_schedule=TemperatureSchedule(initial_temperature)
        )
        
        best_energy = float('inf')
        best_key = None
        
        while iteration < max_iterations:
            sa.run(10000)  # 1000 yerine 10000 iterasyon
            iteration += 10000
            
            if sa.current_energy < best_energy:
                best_energy = sa.current_energy
                best_key = sa.key
                logging.info(f"New best solution found:")
                logging.info(f"- Energy: {best_energy}")
                logging.info(f"- Key: {hex(best_key)}")
                logging.info(f"- Address: {generate_address(best_key)}")
            
            if iteration % 1000000 == 0:  # 10000 yerine 1000000
                logging.info(f"Progress update:")
                logging.info(f"- Iteration: {iteration}/{max_iterations}")
                logging.info(f"- Current energy: {sa.current_energy}")
                logging.info(f"- Best energy so far: {best_energy}")
            
            checkpoint_save(sa.key, sa.current_energy, iteration)
            
            current_address = generate_address(sa.key)
            if current_address == "1MVDYgVaSN6iKKEsbzRUAYFrYJadLYZvvZ":
                logging.info(f"SUCCESS! Found matching private key: {hex(sa.key)}")
                break
        
        logging.info(f"Search completed:")
        logging.info(f"- Final key: {hex(sa.key)}")
        logging.info(f"- Final energy: {sa.current_energy}")
        logging.info(f"- Best energy found: {best_energy}")
        if best_key:
            logging.info(f"- Best key found: {hex(best_key)}")
        
    except Exception as e:
        logging.error(f"Error occurred: {str(e)}", exc_info=True)

if __name__ == '__main__':
    main()
