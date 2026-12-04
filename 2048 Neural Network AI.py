import numpy, copy
import game
from concurrent.futures import ProcessPoolExecutor

rng = numpy.random.default_rng()

def sigmoid(x):
    return 1/(1 + numpy.exp(-x))

def evaluate_model(args):
    model, gen = args
    if gen<7:
        return model.test(5)
    if gen<20:
        return model.test(10)
    if gen<50:
        return model.test(15)
    return model.test(20)

class Model:
    def __init__(self):    
        self.w_I1 = rng.normal(0, 1.0, size=(20,18))
        self.b_1 = rng.normal(0, 1.0, size=20)
        self.w_12 = rng.normal(0, 1.0, size=(20,20))
        self.b_2 = rng.normal(0, 1.0, size=20)
        self.w_2O = rng.normal(0, 1.0, size=(4,20))
        self.b_O = rng.normal(0, 1.0, size=4)

    def test(self, games):
        scores = []
        for _ in range(games):
            n = game.Game()
            while (4-sum(n.check_game_over())):
                board = numpy.array(n.board).flatten()
                inputs = [numpy.log2(n)/16 if n else 0 for n in board] + [numpy.log2(n.score+1)/numpy.log2(3932100 + 1),(numpy.count_nonzero(board == 0))/14]
                inputs = numpy.asarray(inputs)

                L1 = sigmoid((self.w_I1 @ inputs) + self.b_1)
                L2 = sigmoid((self.w_12 @ L1) + self.b_2)
                LO = sigmoid((self.w_2O @ L2) + self.b_O)

                invalids = numpy.asarray(n.check_game_over(), dtype=bool)
                LO[invalids] = -numpy.inf
                                                
                choice = numpy.argmax(LO)

                if choice == 0: moved = n.move_left("l")    #; print("l")
                elif choice == 1: moved = n.move_right("r") #; print("r")
                elif choice == 2: moved = n.move_up("u")    #; print("u")
                elif choice == 3: moved = n.move_down("d")  #; print("d")
                if moved: n.add_block()
            scores += [n.score]
            del n, board, inputs, L1, L2, LO, choice
        return sum(scores)/len(scores)

    def jitter(self):
        self.w_I1 += rng.normal(0, 0.1, size=self.w_I1.shape)
        self.b_1 += rng.normal(0, 0.1, size=self.b_1.shape)
        self.w_12 += rng.normal(0, 0.1, size=self.w_12.shape)
        self.b_2 += rng.normal(0, 0.1, size=self.b_2.shape)
        self.w_2O += rng.normal(0, 0.1, size=self.w_2O.shape)
        self.b_O += rng.normal(0, 0.1, size=self.b_O.shape)

# PARAMETERS
NO_OF_MODELS = 50
NO_OF_GENERATIONS = 100
NO_OF_TOP = 8

# MAIN
models = [Model() for _ in range(NO_OF_MODELS)]

if __name__=="__main__":
    with ProcessPoolExecutor() as executor:
        for g in range(NO_OF_GENERATIONS):
            result = list(executor.map(evaluate_model, [(model, g) for model in models]))

            print(f"Generation {g+1} : Best: {int(max(result))} | Mean: {int(numpy.mean(result))} | Debug: {len(result)}")

            top = [model for model, score in sorted(zip(models, result), key= lambda x: x[1], reverse=True)[:NO_OF_TOP]]
            models = []
            models += list(numpy.array([copy.deepcopy(top) for _ in range(NO_OF_MODELS//NO_OF_TOP)]).flatten())
            for m in models[NO_OF_TOP:]:
                m.jitter()

            models += [Model() for _ in range(NO_OF_MODELS%NO_OF_TOP)]
