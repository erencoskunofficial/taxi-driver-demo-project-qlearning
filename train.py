import numpy as np
import random
from taxi_env import TaxiEnv

def train():
    env = TaxiEnv()
    Q = np.zeros((env.state_n, env.action_n), np.float32)

    eps = 1.0
    for ep in range(10000):
        s = env.reset()

        for _ in range(100):
            valid = env.get_valid_actions()
            if random.random() < eps:
                a = random.choice(np.where(valid==1)[0])
            else:
                a = np.argmax(Q[s] * valid)

            ns,r,d,_ = env.step(a)
            Q[s,a] += 0.1*(r + 0.95*np.max(Q[ns]) - Q[s,a])
            s = ns
            if d: break

        eps = max(0.05, eps*0.9995)

        if ep % 1000 == 0:
            print(f"Episode {ep}, eps={eps:.2f}")

    np.save("q_taxi6.npy",Q)
    print("Egitim tamamlandi, q_taxi6.npy dosyasi kaydedildi")

if __name__ == "__main__":
    train()
