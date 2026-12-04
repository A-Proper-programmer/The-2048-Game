import numpy, copy
import game
from concurrent.futures import ProcessPoolExecutor

rng = numpy.random.default_rng()

def sigmoid(x):
    return 1/(1 + numpy.exp(-x))

def evaluate_model(model):
    return model.test()

class Model:
    def __init__(self):    
        self.w_I1 = rng.uniform(-1.0, 1.0, size=(20,18))
        self.b_1 = rng.uniform(-1.0, 1.0, size=20)
        self.w_12 = rng.uniform(-1.0, 1.0, size=(20,20))
        self.b_2 = rng.uniform(-1.0, 1.0, size=20)
        self.w_2O = rng.uniform(-1.0, 1.0, size=(4,20))
        self.b_O = rng.uniform(-1.0, 1.0, size=4)

    def test(self):
        scores = []
        for _ in range(4):
            n = game.Game()
            while (4-sum(n.check_game_over())):
                board = numpy.array(n.board).flatten()
                inputs = [numpy.log2(n)/16 if n else 0 for n in board] + [numpy.log2(n.score+1)/numpy.log2(3932100 + 1),(numpy.count_nonzero(board == 0))/14]

                L1 = [sigmoid(x) for x in list((self.w_I1 @ inputs) + self.b_1)]
                L2 = [sigmoid(x) for x in list((self.w_12 @ L1) + self.b_2)]
                LO = [sigmoid(x) for x in list((self.w_2O @ L2) + self.b_O)]
                if n.check_game_over()[0]: LO[0] = 0
                if n.check_game_over()[1]: LO[1] = 0
                if n.check_game_over()[2]: LO[2] = 0
                if n.check_game_over()[3]: LO[3] = 0
                                                
                choice = LO.index(max(LO))

                if choice == 0: moved = n.move_left("l")    #; print("l")
                elif choice == 1: moved = n.move_right("r") #; print("r")
                elif choice == 2: moved = n.move_up("u")    #; print("u")
                elif choice == 3: moved = n.move_down("d")  #; print("d")
                if moved: n.add_block()
            scores += [n.score]
            del n, board, inputs, L1, L2, LO, choice
        return sum(scores)/len(scores)

    def jitter(self):
        self.w_I1 += rng.uniform(-0.1, 0.1, size=self.w_I1.shape)
        self.b_1 += rng.uniform(-0.1, 0.1, size=self.b_1.shape)
        self.w_12 += rng.uniform(-0.1, 0.1, size=self.w_12.shape)
        self.b_2 += rng.uniform(-0.1, 0.1, size=self.b_2.shape)
        self.w_2O += rng.uniform(-0.1, 0.1, size=self.w_2O.shape)
        self.b_O += rng.uniform(-0.1, 0.1, size=self.b_O.shape)

# PARAMETERS
NO_OF_MODELS = 40
NO_OF_GENERATIONS = 100
NO_OF_TOP = 8

# MAIN
models = [Model() for _ in range(NO_OF_MODELS)]

if __name__=="__main__":
    for g in range(NO_OF_GENERATIONS):
        with ProcessPoolExecutor() as executor:
            result = list(executor.map(evaluate_model, models))

        print(int(sum(result)/len(result)))
        top = [model for model, score in sorted(zip(models, result), key= lambda x: x[1], reverse=True)[:NO_OF_TOP]]
        models = []
        models += list(numpy.array([copy.deepcopy(top) for _ in range(NO_OF_MODELS//NO_OF_TOP)]).flatten())
        for m in models[NO_OF_TOP:]:
            m.jitter()

        models += [Model() for _ in range(NO_OF_MODELS%NO_OF_TOP)]
