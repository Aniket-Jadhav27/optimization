"""
Traveling Salesman Problem solved using Simulated Annealing.

Input file:
    india_cities.txt

The program:
1. Reads city names from india_cities.txt
2. Uses predefined coordinates for the cities
3. Calculates total route distance
4. Applies Simulated Annealing
5. Prints the best route
6. Displays the final path with city names
"""

import numpy as np
import matplotlib.pyplot as plt
import random
from math import sqrt, exp


# ==============================================================
# Distance between two cities
# ==============================================================

def Distance(P1, P2):

    if P1 == P2:
        return 0.0

    d = sqrt(
        (P1[0] - P2[0]) ** 2 +
        (P1[1] - P2[1]) ** 2
    )

    return d


# ==============================================================
# Calculate total distance of the route
# ==============================================================

def TotalDistance(P, seq):

    dist = 0.0
    N = len(seq)

    # Distance between consecutive cities
    for i in range(N - 1):
        dist += Distance(
            P[seq[i]],
            P[seq[i + 1]]
        )

    # Return to starting city
    dist += Distance(
        P[seq[N - 1]],
        P[seq[0]]
    )

    return dist


# ==============================================================
# Read cities from india_cities.txt
# ==============================================================

def readCities(PNames):

    P = []

    # Coordinates are stored locally.
    # Format:
    # city : (longitude, latitude)

    coordinates = {

        "Agartala": (91.28, 23.83),
        "Ahmedabad": (72.58, 23.02),
        "Aizawl": (92.72, 23.73),
        "Amritsar": (74.88, 31.64),

        "Bengaluru": (77.59, 12.98),
        "Bhopal": (77.40, 23.26),
        "Bhubaneswar": (85.84, 20.26),
        "Chandigarh": (76.78, 30.73),

        "Chennai": (80.27, 13.08),
        "Cuttack": (85.88, 20.47),
        "Dehradun": (78.04, 30.33),
        "Delhi": (77.22, 28.67),

        "Gangtok": (88.61, 27.33),
        "Guwahati": (91.75, 26.18),
        "Hyderabad": (78.47, 17.36),
        "Imphal": (93.94, 24.80),

        "Indore": (75.87, 22.72),
        "Itanagar": (93.62, 27.10),
        "Jammu": (74.86, 32.72),
        "Jaipur": (75.82, 26.92),

        "Kanpur": (80.33, 26.45),
        "Kavaratti": (72.64, 10.57),
        "Kolkata": (88.36, 22.57),
        "Kohima": (94.11, 25.68),

        "Leh": (77.58, 34.15),
        "Lucknow": (80.95, 26.85),
        "Mumbai": (72.88, 19.08),
        "Nagpur": (79.09, 21.15),

        "Panaji": (73.83, 15.49),
        "Patana": (85.14, 25.59),
        "Port Blair": (92.73, 11.62),
        "Pune": (73.86, 18.52),

        "Puducherry": (79.81, 11.94),
        "Raipur": (81.63, 21.25),
        "Ranchi": (85.31, 23.34),
        "Shillong": (91.89, 25.58),

        "Shimla": (77.17, 31.10),
        "Srinagar": (74.80, 34.08),
        "Thiruvananthapuram": (76.94, 8.52),
        "Visakhapatnam": (83.22, 17.69)
    }

    # Open the required data file
    with open("./india_cities.txt", "r", encoding="utf-8") as file:

        for line in file:

            city = line.strip()

            # Ignore empty lines
            if city == "":
                continue

            # Check whether coordinates are available
            if city not in coordinates:

                raise ValueError(
                    "Coordinates not available for city: "
                    + city
                )

            x, y = coordinates[city]

            print(
                "City[%2d] = %s (%5.2f, %5.2f)"
                % (
                    len(PNames),
                    city,
                    x,
                    y
                )
            )

            P.append([x, y])
            PNames.append(city)

    return P


# ==============================================================
# Plot the TSP route
# ==============================================================

def Plot(seq, P, dist, PNames):

    # Create route points
    Pt = [
        P[seq[i]]
        for i in range(len(seq))
    ]

    # Return to starting city
    Pt.append(P[seq[0]])

    Pt = np.array(Pt)

    plt.figure(figsize=(16, 10))

    # Draw route
    plt.plot(
        Pt[:, 0],
        Pt[:, 1],
        "-o",
        linewidth=1.5
    )

    # Display city names
    for i in range(len(P)):

        plt.annotate(
            PNames[i],
            (
                P[i][0],
                P[i][1]
            ),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=8
        )

    plt.title(
        "Traveling Salesman Problem "
        "using Simulated Annealing"
    )

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.suptitle(
        "Total Distance = %.4f"
        % dist,
        y=0.94
    )

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    plt.show()


# ==============================================================
# Swap operation
# ==============================================================

def swap(P, seq, dist, N1, N2, temp, nCity):

    N1L = N1 - 1

    if N1L < 0:
        N1L += nCity

    N1R = N1 + 1

    if N1R >= nCity:
        N1R = 0

    N2L = N2 - 1

    if N2L < 0:
        N2L += nCity

    N2R = N2 + 1

    if N2R >= nCity:
        N2R = 0

    I1 = seq[N1]
    I2 = seq[N2]

    I1L = seq[N1L]
    I1R = seq[N1R]

    I2L = seq[N2L]
    I2R = seq[N2R]

    delta = 0.0

    # Remove old connections
    delta -= Distance(
        P[I1L],
        P[I1]
    )

    delta -= Distance(
        P[I2],
        P[I2R]
    )

    # Add new connections
    delta += Distance(
        P[I1L],
        P[I2]
    )

    delta += Distance(
        P[I1],
        P[I2R]
    )

    # Additional connections for non-adjacent cities
    if (
        N1 != N2L
        and N1R != N2
        and N1R != N2L
        and N2 != N1L
    ):

        delta += Distance(
            P[I2],
            P[I1R]
        )

        delta += Distance(
            P[I2L],
            P[I1]
        )

        delta -= Distance(
            P[I1],
            P[I1R]
        )

        delta -= Distance(
            P[I2L],
            P[I2]
        )

    # Acceptance probability
    prob = 1.0

    if delta > 0.0:

        prob = exp(
            -delta / temp
        )

    rndm = random.random()

    # Accept solution
    if rndm < prob:

        dist += delta

        seq[N1] = I2
        seq[N2] = I1

        return dist, True

    return dist, False


# ==============================================================
# Reverse operation
# ==============================================================

def reverse(
    P,
    seq,
    dist,
    N1,
    N2,
    temp,
    nCity
):

    N1L = N1 - 1

    if N1L < 0:
        N1L += nCity

    N2R = N2 + 1

    if N2R >= nCity:
        N2R = 0

    # Check valid reverse operation
    if (
        N1 == N2R
        or N2 == N1L
    ):

        return dist, False

    # Calculate change in distance
    delta = (

        Distance(
            P[seq[N1L]],
            P[seq[N2]]
        )

        +

        Distance(
            P[seq[N1]],
            P[seq[N2R]]
        )

        -

        Distance(
            P[seq[N1L]],
            P[seq[N1]]
        )

        -

        Distance(
            P[seq[N2]],
            P[seq[N2R]]
        )
    )

    # Acceptance probability
    prob = 1.0

    if delta > 0.0:

        prob = exp(
            -delta / temp
        )

    rndm = random.random()

    # Accept solution
    if rndm < prob:

        dist += delta

        # Reverse the selected part of the route
        i = N1
        j = N2

        while i < j:

            seq[i], seq[j] = (
                seq[j],
                seq[i]
            )

            i += 1
            j -= 1

        return dist, True

    return dist, False


# ==============================================================
# Main program
# ==============================================================

if __name__ == "__main__":

    # ----------------------------------------------------------
    # Read city names and coordinates
    # ----------------------------------------------------------

    PNames = []

    P = readCities(PNames)

    nCity = len(P)

    # ----------------------------------------------------------
    # Simulated Annealing parameters
    # ----------------------------------------------------------

    maxTsteps = 250

    # Cooling factor
    fCool = 0.9

    # Number of iterations at each temperature
    maxSwaps = 2000

    # Maximum accepted solutions
    maxAccepted = 10 * nCity

    # ----------------------------------------------------------
    # Initial route
    # ----------------------------------------------------------

    seq = np.arange(
        0,
        nCity,
        1
    )

    # Randomize initial route
    np.random.shuffle(seq)

    # Initial distance
    dist = TotalDistance(
        P,
        seq
    )

    # Starting temperature
    temp = 10.0 * dist

    print("\n")
    print("=" * 70)
    print("INITIAL SOLUTION")
    print("=" * 70)

    print("Initial sequence:")
    print(seq)

    print(
        "\nNumber of cities = %3d"
        % nCity
    )

    print(
        "Initial distance  = %.6f"
        % dist
    )

    print(
        "Initial temperature = %.6f"
        % temp
    )

    print("=" * 70)

    # ----------------------------------------------------------
    # Simulated Annealing
    # ----------------------------------------------------------

    oldDist = 0.0

    convergenceCount = 0

    bestSeq = seq.copy()

    bestDist = dist

    for t in range(
        1,
        maxTsteps + 1
    ):

        # Stop if temperature becomes very small
        if temp < 1.0e-6:
            break

        accepted = 0

        iteration = 0

        # ------------------------------------------------------
        # Perform swaps/reversals at current temperature
        # ------------------------------------------------------

        while iteration <= maxSwaps:

            # Select first city
            N1 = random.randrange(
                nCity
            )

            # Select second city
            N2 = random.randrange(
                nCity
            )

            while N2 == N1:

                N2 = random.randrange(
                    nCity
                )

            # Make N1 smaller than N2
            if N2 < N1:

                N1, N2 = N2, N1

            # Randomly choose swap or reverse
            chk = random.uniform(
                0,
                1
            )

            # --------------------------------------------------
            # Swap operation
            # --------------------------------------------------

            if (
                chk < 0.5
                and N1 + 1 != N2
                and N1 != ((N2 + 1) % nCity)
            ):

                dist, flag = swap(
                    P,
                    seq,
                    dist,
                    N1,
                    N2,
                    temp,
                    nCity
                )

            # --------------------------------------------------
            # Reverse operation
            # --------------------------------------------------

            else:

                dist, flag = reverse(
                    P,
                    seq,
                    dist,
                    N1,
                    N2,
                    temp,
                    nCity
                )

            # Count accepted moves
            if flag:

                accepted += 1

            # Update best solution
            if dist < bestDist:

                bestDist = dist
                bestSeq = seq.copy()

            iteration += 1

        # ------------------------------------------------------
        # Print iteration information
        # ------------------------------------------------------

        print(
            "Iteration: %3d   "
            "Temperature: %10.6f   "
            "Distance: %12.6f"
            % (
                t,
                temp,
                dist
            )
        )

        # ------------------------------------------------------
        # Check convergence
        # ------------------------------------------------------

        if abs(
            dist - oldDist
        ) < 1.0e-4:

            convergenceCount += 1

        else:

            convergenceCount = 0

        if convergenceCount >= 4:

            print(
                "\nAlgorithm converged."
            )

            break

        # ------------------------------------------------------
        # Reduce temperature
        # ------------------------------------------------------

        temp *= fCool

        oldDist = dist

    # ==========================================================
    # Final result
    # ==========================================================

    print("\n")
    print("=" * 70)
    print("FINAL RESULT - TRAVELING SALESMAN USING SA")
    print("=" * 70)

    print(
        "\nMinimum total distance = %.6f"
        % bestDist
    )

    print("\nBest route:")

    # Print every city
    for i in range(nCity):

        cityIndex = bestSeq[i]

        print(
            "%2d. %s"
            % (
                i + 1,
                PNames[cityIndex]
            )
        )

    # Return to starting city
    print(
        "%2d. %s (Return to Start)"
        % (
            nCity + 1,
            PNames[bestSeq[0]]
        )
    )

    print("=" * 70)

    # ==========================================================
    # Final path tracing graph
    # ==========================================================

    Plot(
        bestSeq,
        P,
        bestDist,
        PNames
    )