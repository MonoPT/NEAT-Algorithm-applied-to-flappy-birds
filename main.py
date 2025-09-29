from src import game_manager
import os
import neat

def main():
    local_dir = os.path.dirname(__file__)
    neat_config = os.path.join(local_dir, "config-feedforward")

    config = neat.Config(
        neat.DefaultGenome, 
        neat.DefaultReproduction,
        neat.DefaultSpeciesSet, 
        neat.DefaultStagnation,
        neat_config
    )

    p = neat.Population(config)
    p.add_reporter(neat.StdOutReporter(True))
    
    stats = neat.StatisticsReporter()
    p.add_reporter(stats)

    winner = p.run(game_manager.main, 50)
    

if __name__ == "__main__":
    main()
