#!/usr/bin/env python3
"""Genetic algorithm — tournament selection, crossover, mutation."""
import random
class GA:
    def __init__(self,pop_size=100,gene_length=20,mutation_rate=0.01):
        self.ps=pop_size;self.gl=gene_length;self.mr=mutation_rate
    def random_individual(self):return[random.randint(0,1) for _ in range(self.gl)]
    def fitness(self,ind):return sum(ind)  # maximize ones
    def tournament(self,pop,k=3):
        selected=random.sample(pop,k);return max(selected,key=self.fitness)
    def crossover(self,p1,p2):
        pt=random.randint(1,self.gl-1);return p1[:pt]+p2[pt:],p2[:pt]+p1[pt:]
    def mutate(self,ind):
        return[1-g if random.random()<self.mr else g for g in ind]
    def evolve(self,generations=100):
        pop=[self.random_individual() for _ in range(self.ps)]
        for gen in range(generations):
            new_pop=[]
            while len(new_pop)<self.ps:
                p1,p2=self.tournament(pop),self.tournament(pop)
                c1,c2=self.crossover(p1,p2)
                new_pop.extend([self.mutate(c1),self.mutate(c2)])
            pop=new_pop[:self.ps]
        return max(pop,key=self.fitness)
def main():
    random.seed(42);ga=GA(50,20,0.01)
    best=ga.evolve(50);print(f"Best: {sum(best)}/{len(best)} ones")
if __name__=="__main__":main()
