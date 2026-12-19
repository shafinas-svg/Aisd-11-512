class Solution:
    def accountsMerge(self, accounts):
        parent = {}
        size = {}
        names = {}

        def find(email):
            if parent[email] != email:
                parent[email] = find(parent[email])
            return parent[email]

        def union(a, b):
            a, b = find(a), find(b)
            if a == b:
                return
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

        for account in accounts:
            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                    size[email] = 1
                    names[email] = account[0]
                union(account[1], email)

        groups = {}
        for email in parent:
            root = find(email)
            groups.setdefault(root, []).append(email)

        result = []
        for root, emails in groups.items():
            result.append([names[root]] + sorted(emails))
        return result
