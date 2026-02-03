types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

used_tickets = []
def remove_duplicates(tickets):
    unique_tickets = []
    for ticket in tickets:
        if ticket not in used_tickets:
            used_tickets.append(ticket)
            unique_tickets.append(ticket)
    return unique_tickets

def get_tickets_by_type(types, tickets):
    tickets_by_type = {}
    for level, type in types.items():
        level_tickets = tickets[level]
        unique_tickets = remove_duplicates(level_tickets)
        tickets_by_type[type] = unique_tickets
    print(tickets_by_type)

get_tickets_by_type(types, tickets)
