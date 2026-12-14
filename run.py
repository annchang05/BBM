from processing_utils import * # extract_participant_data
from stats_funcs import *

# subject_path = "Data\OpenCapData_2b13ffb5-df7e-4873-a2fc-4d2ad88bfc8e"
# squat_conditions = ["unweighted.mot", "weighted_10p.mot", "weighted_25p.mot"]
 
# all_stats = {}
# for condition in squat_conditions:
#     all_stats[condition] = extract_participant_data(subject_path, condition)
# stats = extract_participant_data(subject_path, condition)

participants = {'A':'Data\OpenCapData_ce734903-11c7-42e5-883b-1896e7a884bc', 
                'B':'Data\OpenCapData_57058542-0829-44f0-a325-9acd356548e5', 
                'C':'Data\OpenCapData_44759cf8-6e09-44fd-a3b1-098a737dcd64', 
                'D':'Data\OpenCapData_3ea9b379-e1a5-47e8-b716-0ecdb9ab5b01', 
                'E':'Data\OpenCapData_8bac1f46-4140-4b3e-81f0-aea6436fa3f6', 
                'F':'Data\OpenCapData_db8e954a-8226-4388-9aaa-4db398d4fd26', 
                'G':'Data\OpenCapData_236b1009-ff67-4357-8c4d-6602160f1d13', 
                'H':'Data\OpenCapData_80b6c3b3-e148-4563-9d47-58cf1a5ef5d7', 
                'I':'Data\OpenCapData_4ceea288-8f4b-4304-897f-e4721a96ca0d', 
                'J':'Data\OpenCapData_66c4d455-aeb5-4b2b-86a8-15d2fec5ad2d', 
                'K':'Data\OpenCapData_2b13ffb5-df7e-4873-a2fc-4d2ad88bfc8e', 
                'L':'Data\OpenCapData_dfafe0fc-6dcc-47bb-ab78-96eef1eb37f0', 
                'M':'Data\OpenCapData_092dcbf9-59a3-456f-a321-f72af449426f', 
                'N':'Data\OpenCapData_81e0d5ee-3aa9-4869-95cd-8298fa1438bb'} 

# extract each participant matrix into the participants dictionary
for name, participant in participants.items():
    participants[name] = extract_des_angles(participant)

#print(participants) <--- this extracts both participants into a dictionary
# BETWEEN TESTING

#average matrices for each participant in new dictionary (p_avg)
p_avg = {name: avg_angles(matrix) for name, matrix in participants.items()}
#print(p_avg) <--- has both m & n in a dictionary

# #find untrained averages 
# untrained = ['E', 'F','G','L','M']
# untrained_matrix = untrained_avgs(p_avg[untrained[0]], p_avg[untrained[1]], 
#                                   p_avg[untrained[2]], p_avg[untrained[3]], p_avg[untrained[4]])

# #find trained averages
# trained = ['A', 'B', 'C', 'D','H','I','J','K','N']
# trained_matrix = trained_avgs(p_avg[trained[0]], p_avg[trained[1]], 
#                                   p_avg[trained[2]], p_avg[trained[3]], p_avg[trained[4]],
#                                   p_avg[trained[5]], p_avg[trained[6]], 
#                                   p_avg[trained[7]], p_avg[trained[8]])

# #find p-values
# between_pvals = between_t_testing(untrained_matrix, trained_matrix)
# print(between_pvals)

# find average of trained and untrained matrices
#avg_untrained_matrix = avg_angles(untrained_matrix)
#avg_trained_matrix = avg_angles(trained_matrix)

# find std of traiend and untrained matrices
std_untrained_matrix = np.std(untrained_matrix, axis=2, ddof=1)
std_trained_matrix = np.std(trained_matrix, axis=2, ddof=1)
#plot!
#between_bar_charts2(avg_untrained_matrix, avg_trained_matrix, between_pvals)
between_bar_charts2(avg_untrained_matrix, avg_trained_matrix, std_untrained_matrix, std_trained_matrix, between_pvals)


# WITHIN TESTING 

#anova matrices for each participant in new dictionary (anova_pvals)
anova_pvals = {name: within_ANOVA(matrix) for name, matrix in participants.items()}
#print(anova_pvals) this prints both M and N in the dictionary 

# get ttest p-vals (w/ Bonferroni correction) and put in a new dictionary, within_pvals
within_pvals = {name: within_t_testing(participants[name],anova_pvals[name]) for name in anova_pvals.keys()}

#print(within_pvals)

# hip flexion (right)
averages_matrix_hfr = []
letters_hfr = []
for key in anova_pvals.keys():
    vector = MEM_vector(p_avg[key], within_pvals[key], 0)
    if (vector[0] != 300):
        averages_matrix_hfr.append(vector)
        letters_hfr.append(key)

# hip flexion (left)
averages_matrix_hfl = []
letters_hfl = []
for key in anova_pvals.keys():
    vector = MEM_vector(p_avg[key], within_pvals[key], 1)
    if (vector[0] != 300):
        averages_matrix_hfl.append(vector)
        letters_hfl.append(key)

# hip adduction (right)
averages_matrix_har = []
letters_har = []
for key in anova_pvals.keys():
    vector = MEM_vector(p_avg[key], within_pvals[key], 2)
    if (vector[0] != 300):
        averages_matrix_har.append(vector)
        letters_har.append(key)

# hip adduction (left)
averages_matrix_hal = []
letters_hal = []
for key in anova_pvals.keys():
    vector = MEM_vector(p_avg[key], within_pvals[key], 3)
    if (vector[0] != 300):
        averages_matrix_hal.append(vector)
        letters_hal.append(key)

# trunk extension
averages_matrix_te = []
letters_te = []
for key in anova_pvals.keys():
    vector = MEM_vector(p_avg[key], within_pvals[key], 8)
    if (vector[0] != 300):
        averages_matrix_te.append(vector)
        letters_te.append(key)

# print(averages_matrix_hfr)
# print(letters_hfr)

# run mem_chart for all of the angles that we need
MEM_chart(averages_matrix_hfr, letters_hfr,'Hip Flexion (r)')  
MEM_chart(averages_matrix_hfl, letters_hfl,'Hip Flexion (l)') 
MEM_chart(averages_matrix_har, letters_har,'Hip Adduction (r)') 
MEM_chart(averages_matrix_hal, letters_hal,'Hip Adduction (l)') 
MEM_chart(averages_matrix_te, letters_te,'Trunk Extension') 

# plot!
#for key in within_pvals.keys():
    #within_bar_chart(p_avg[key],within_pvals[key],key)