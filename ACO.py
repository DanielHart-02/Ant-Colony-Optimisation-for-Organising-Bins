import random
import numpy as np
import matplotlib.pyplot as plt

# This function populates a list of variable length with integers
# incrementing from 1 to the desired number of items
def creationOfItems(number_of_items:int):
    '''
        Parameters:
            number_of_items(int): the length of the list
                            of items chosen for the problem
        Returns:
            item_list(list): populated list of items with an integer value
    '''
    item_list = [(size+1) for size in range(number_of_items)]
    return item_list

# This function creates an array of variable length and width,
# then populating it with random floats from 0 to 1
def antPheromoneInitialisation(number_of_bins:int, number_of_items:int):
    '''
        Parameters:
            number_of_bins(int): the size of the second dimension of the array
            number_of_items(int): the sie of the first dimension of the array
        Returns:
            pheromone_store(np.ndarray): the actualised array of floats from 0 to 1
    '''
    pheromone_store = np.random.uniform(0, 1, size=(number_of_items,number_of_bins))
    return pheromone_store

# This function takes an array of pheromones and works out
# a probability for each choice for a bin for an item and
# saves it in an array in the same index as the choice
def antPheromoneProbabilities(
    pheromone_array:np.ndarray,
    number_of_bins:int,
    number_of_items:int
    ):
    '''
        Parameters:
            pheromone_array(np.ndarray): the array of values that
                                        need the probability worked out
            number_of_bins(int): the size of the second dimension of the array
            number_of_items(int): the size of the first dimension of the array
        Returns:
            pheromone_probability(np.ndarray): the array of probabilities
                                        for each choice
    '''
    pheromone_probability = np.zeros((number_of_items, number_of_bins))
    for item_number in range(number_of_items):
        probability_sum = 0
        # sums the total of all pheromones of a single item
        for bin_number in range(number_of_bins):
            probability_sum += pheromone_array[item_number, bin_number]
        # saves the specific probability to the empty array
        for bin_number in range(number_of_bins):
            pheromone_probability[item_number, bin_number] = pheromone_array[
                item_number, bin_number
                ]/probability_sum
    return pheromone_probability

# This function creates a list of all the bins then chooses a bin from the
# list based on the probability array then appends it to the path list
def antChoiceOfItems(
    pheromone_probability:np.ndarray,
    number_of_bins:int,
    number_of_items:int):
    '''
        Parameters:
            pheromone_probability(np.ndarray): the array of probabilities
                                based on the pheromone
            number_of_bins(int): the amount of bins in order to
                                match with the array
            number_of_items(int): the amount of items in order to
                                match with the array
        Returns:
            path(list): the bins in the order the ant visited them in
    '''
    path = []
    bins = []
    # creation of the choice for the ants
    for bin_number in range(number_of_bins):
        bins.append(bin_number+1)
    for item_choice in range(number_of_items):
        # where the ant chooses it's path
        probablities = pheromone_probability[item_choice]
        choice = random.choices(bins, weights = probablities)
        path.append(choice[0])
    return path

# This function takes the total size of the bins that the ant split the
# items into and finds the difference between the largest and smallest bin
def antPathChoiceFitness(item_list:list, ant_path:list, number_of_bins:int):
    '''
        Parameters:
            item_list(list): the list of items that the ants
                            chose to put in the bins
            ant_path(list): the list of the bins chosen for
                            each item by the ants
            number_of_bins(int): to determine the amount of bins used
        Returns:
            path_fitness(int): the integer value that represents
                            how efficient the path is 
    '''
    bins = []
    for bin_number in range(number_of_bins):
        # resets the bin size for each iteration
        bin_size = 0
        for items_number in range(len(item_list)):
            # adds the size of the item to the bin size if the bin
            # was selected on the ant path
            if ant_path[items_number] == bin_number+1:
                bin_size += item_list[items_number]
        bins.append(bin_size)
    # finds the difference between the largest and smallest
    # bin from the list of bin sizes
    path_fitness = (max(bins) - min(bins))
    return path_fitness

# This function evaporates the pheromone based on the
# pheromone evaporation rate and saves it to the array
def antPheromoneEvaporation(
    pheromone_array:np.ndarray,
    number_of_items:int,
    number_of_bins:int,
    evaporation_rate:float
    ):
    '''
        Parameters:
            pheromone_array(np.ndarray): the array of pheromones
                                    needed to evaporate
            number_of_bins(int): the second dimesion of the array
            number_of_items(int): the first dimension of the array
            evaporation_rate(float): the percentage of the pheromone
                                    that should be evaporated as a decimal
        Returns:
            pheromone_array(np.ndarray): the updated pheromone array with
                                    new values for all the pheromones
    '''
    for item_update in range(number_of_items):
            for bin_update in range(number_of_bins):
                # the maths that updates the phermones
                pheromone_array[item_update, bin_update] = (
                    pheromone_array[item_update, bin_update])*(1-evaporation_rate
                    )
    return pheromone_array

# This function updates the pheromones by increasing them
# based on the efficiency of the paths taken by the ants
def antPheromoneUpdate(
    pheromone_array_new:np.ndarray,
    number_of_items:int,
    ant_path:list,
    path_fitness:int
    ):
    '''
        Parameters:
            pheromone_array_new(np.ndarray): the array of the pheromones
                            that needs to be updated, called
                            _new for logical understanding
            number_of_items(int): the length of the ant_path list
            ant_path(list): list of chosen bins for each item
            path_fitness(int): the integer value that represents
                            the efficiency of the path
        Returns:
            pheromone_array_new(np.ndarray): the updated pheromone array
    '''
    for bin_number in range(number_of_items):
        # gets the bin chosen by the ant path
        pheromone_update = ant_path[bin_number]
        try:
            # updates the path if it non-zero by increasing the
            # value by a given value over the fitness
            pheromone_array_new[
                bin_number, pheromone_update-1
                ] = pheromone_array_new[
                    bin_number, pheromone_update-1
                    ]+(100/path_fitness)
        except ZeroDivisionError:
            # if the path fitness is zero then it increases the pheromone
            # by a large arbitrary amount as it has a perfect solution
            pheromone_array_new[bin_number, pheromone_update-1
                ] = pheromone_array_new[bin_number, pheromone_update-1
                    ]+(100/0.00001)
    return pheromone_array_new

# This function compiles all the other functions together by
# creating the items, initialising the pheromone array, then
# looping working out the probabilties, choosing the bins,
# finding the efficiency value of the path, updating the pheromone
# and saving the difference to an empty array, evaporating the old
# pheromone array and adding the new and the old arrays together,
# by as many evaluations as specified, returning the best path and value 
def antColonyOptimisation(
    number_of_items:int,
    number_of_bins:int,
    evaporation_rate:float,
    number_of_evaluations:int,
    number_of_ants:int
    ):
    '''
        Parameters:
            number_of_items(int): the number of items specified
                                for the bin-packing problem given
            number_of_bins(int): the number of bins specified
                                for the bin-packing problem given
            evaporation_rate(float): the percentage of pheromone to be
                                evaporated after each iteration as a decimal
            number_of_evaluations(int): the number of paths to give
                                satisfactory results
            number_of_ants(int): the number of paths per iteration
                                to give satisfactory results
        Returns:
            best_path(list): the list of the most efficient path an ant
                                found from the algorithm
            best_path_score(int): the efficiency value of the best path
    '''
    #tracks the iteration for the graph
    iteration = 1
    evaluations = 0
    best_path = []
    # arbitrary large value for the paths to have a better efficiency value than
    best_path_score = 100000000
    avg_scores_per_iteration = []
    best_path_iteration = []
    count_best_path = 0
    item_list = creationOfItems(number_of_items)
    pheromone_array = antPheromoneInitialisation(number_of_bins, number_of_items)
    # checks if the evaluation conditions were met
    while evaluations < number_of_evaluations:
        # creation of all zero array of same size as pheromone array to store
        # the updated pheromones from each path in order to add after
        # evaporating the old pheromone array and it resets after each iteration
        pheromone_array_new = np.zeros((number_of_items, number_of_bins))
        probability_array = antPheromoneProbabilities(
            pheromone_array, number_of_bins, number_of_items
            )
        iteration_scores = []
        for ant in range(number_of_ants):
            ant_path = antChoiceOfItems(
                probability_array, number_of_bins, number_of_items
                )
            path_score = antPathChoiceFitness(item_list, ant_path, number_of_bins)
            pheromone_array_new = antPheromoneUpdate(
                pheromone_array_new, number_of_items, ant_path, path_score
                )
            # increments evaluations for each path created
            evaluations += 1
            iteration_scores.append(path_score)
            if path_score < best_path_score:
                best_path_iteration.append(iteration)
                count_best_path += 1
                best_path_score = path_score
                best_path = ant_path
        avg_path_score = np.mean(iteration_scores)
        avg_scores_per_iteration.append(avg_path_score)
        iteration += 1
        pheromone_array = antPheromoneEvaporation(
            pheromone_array, number_of_items, number_of_bins, evaporation_rate
            )
        # adds pheromone update from the paths travelled to the pheromone
        # update from evaporating the previous pheromone array
        pheromone_array = np.add(pheromone_array, pheromone_array_new)
    return (
        best_path,
        best_path_score,
        avg_scores_per_iteration,
        best_path_iteration,
        count_best_path
    )

# Model contruction of a problem
'''
(
    best_path,
    best_path_score,
    avg_scores_per_iteration,
    best_path_iteration,
    count_best_path
) = antColonyOptimisation(
    500,10,0.4,10000,10
    )
'''

# This graph shows the history of iteration numbers of when a new best path is found
plt.plot(
    range(1, count_best_path + 1),
    best_path_iteration, marker='o'
    )
plt.xlabel('Number of New Best Path')
plt.ylabel('Iteration Number Of New Best Path')
plt.title(
    'Ant Colony Optimization: Tracking Best Path Discovery Across Iterations'
    )
plt.show()

#This graph plots the average fitness value against its iteration
plt.plot(
    range(1, len(avg_scores_per_iteration) + 1),
    avg_scores_per_iteration, marker='o'
    )
plt.xlabel('Iteration')
plt.ylabel('Average Path Score')
plt.title(
    'Ant Colony Optimization: Average Path Score Trend Across Iterations'
    )
plt.show()
