from scipy import stats

class Stats:

    @classmethod
    def shapiro_test(cls, data):
        stat, p = stats.shapiro(data)
        print('-----' * 10)
        print('Shapiro-Wilk Тест: \n')
        print(f'Statistic: {stat:.3f}, p-value: {p:.3f}')
        alpha = 0.05
        if p > alpha:
            print('Probably normally distributed data (accepted H0)')
        else:
            print('Probably not normally distributed data (reject H0)')

    @classmethod
    def chi2_test(cls, data1, data2):
        chi2, p, dof, expected = stats.chi2_contingency(data1, data2)
        print('-----' * 10)
        print('Chi2 Squre Test: \n')
        print(f'Statistic: {chi2:.3f}, p-value: {p:.3f}')
        alpha = 0.05
        if p > alpha:
            print('Probably independent (accepted H0)')
        else:
            print('Probably dependent ( reject H0)')