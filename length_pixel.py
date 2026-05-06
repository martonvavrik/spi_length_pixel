def length_pixel(preset,shot=10000,err=False):
    """
    Parameters
    ----------
    preset : TYPE
        Diagnostic name, like "gap1_g".
    shot : TYPE, optional
        shotnumber. The default is 10000 to give the most recent.
    err : TYPE, optional
        If true, the function returns the relative deviation. The default is False.

    Returns
    -------
    TYPE
        The mm/pixel length calibration (or rel. error).

    """
    if shot<1028:
        if preset=="gap1_ver":
            if err: return 0.003/0.312 
            return 0.316 #mm/pixel, for GAP1 schlieren
            # 0.310 0.314 0.309 0.313 0.320 0.320 0.313
        if preset=="gap1_hor":
            if err: return 0.004/0.233
            return 0.233 #mm/pixel, for GAP1 shadow
            # 0.229 0.236 0.235
    if preset=="gap3_ver":
        if shot >= 1727: #
            if err: return 0.03
            return 0.138 #mm/pixel, 
        elif shot > 955: #wide flight tube
            if err: return 0.004/0.21
            return 0.21 #mm/pixel, for GAP3 shadow
        elif shot > 370:
            if err: return 0.004/0.1752
            return 0.170 #mm/pixel, for GAP3 shadow
            # 0.171 0.177 0.169 0.172 0.168 0.169 0.167
        else:
            if err: return 0.003/0.151
            return 0.151 #mm/pixel, for GAP3 shadow
            # 0.150 0.152
    if preset=="gap3_hor":
        if shot > 1924: #funnel exp
            if err: return 0.03
            return 0.2817 #mm/pixel, 
        elif shot > 985: #wide flight tube, shadowgraphy
            if err: return 0.001/0.273
            return 0.273 #0.273 0.272 0.275 0.274 0.273 0.2723 0.2733 0.2723 0.2726 0.272 
        if shot > 955: #wide flight tube
            if err: return 0.004/0.28
            return 0.278 #mm/pixel, for GAP3 schlieren/new shadow
        if shot > 500:
            if err: return 0.003/0.337
            return 0.347 #mm/pixel, for GAP3 schlieren
            #0.357 0.337
        else:
            if err: return 0.004/0.168
            return 0.168 #mm/pixel, for GAP3 shadow
    if shot>=1028:
        if preset == "gap1a":
            if shot > 1400:
                if err: return 0.006/0.1551
                return 0.1551
            elif shot > 1000:
                if err: return 0.003/0.218
                else: return 0.218 #0.166 0.169 0.167 0.167 0.171 0.169 0.163 0.171 0.172 0.168 
        if preset == "gap1d":
            if shot > 1400:
                if err: return 0.006/0.223
                return 0.2235
        if preset == "gap1e":
            if shot > 1924: #funnel exp
                if err: return 0.03
                return 0.23375 #mm/pixel, 
            elif shot > 1000:
                if err: return 0.006/0.213
                else: return 0.213 #0.208 0.208 0.208 0.208 0.208 0.21 0.208 0.211 0.22 0.217 0.221 0.222 0.22
        if preset == "gap1f":
            if shot > 1924: #funnel exp
                if err: return 0.03
                return 0.187 #mm/pixel, 
            elif shot > 1000: #not actually done in this location
                if err: return 0.05/0.213
                else: return 0.213 #0.208 0.208 0.208 0.208 0.208 0.21 0.208 0.211 0.22 0.217 0.221 0.222 0.22
        if preset == "gap1g":
            if shot > 1924: #funnel exp
                if err: return 0.03
                return 0.1977 #mm/pixel, 
            elif shot > 1000:
                if err: return 0.006/0.213
                else: return 0.213 #0.208 0.208 0.208 0.208 0.208 0.21 0.208 0.211 0.22 0.217 0.221 0.222 0.22
        if preset == "gap1h":
            if shot > 1056:
                if err: return 0.002/0.168
                else: return 0.168 #0.166 0.169 0.167 0.167 0.171 0.169 0.163 0.171 #Schlieren
            else:
                if err: return 0.001/0.179
                else: return 0.179 #0.179 0.178 0.180 0.180 0.179 0.178 0.179 0.180 0.181 #Shadowgraphy
        if preset == "gap1i_ver":
            if shot > 1924: #funnel exp
                if err: return 0.03
                return 0.2104 #mm/pixel, 
            elif shot > 1000:
                if err: return 0.006/0.213
                else: return 0.213 #0.208 0.208 0.208 0.208 0.208 0.21 0.208 0.211 0.22 0.217 0.221 0.222 0.22
        if preset == "gap1i_hor":
            if shot > 1924: #funnel exp
                if err: return 0.03
                return 0.224 #mm/pixel, 
            elif shot > 1717:
                if err: return 0.00035
                else: return 0.22991
            if shot > 1400:
                if err: return 0.015
                else: return 0.2275
    return False
