import {useEffect, useState} from "react";
import {MiniappHeader, useSafeArea} from "@mentra/miniapp/ui";
import type {Heads} from "../shared/channels";

export function App() {
  const {insets} = useSafeArea();
  const [h, setH] = useState<Heads | null>(null);
  useEffect(() => mentra.on("heads-up", setH), []);
  return (
    <div className="app" style={{paddingTop: insets.top, paddingBottom: insets.bottom, paddingLeft: insets.left, paddingRight: insets.right}}>
      <MiniappHeader title="Place Rules Check" />
      <main className="content">
        {h ? (
          <>
            <p><b>{h.line}</b></p>
            {h.source ? <p>Source: <a href={h.source}>{h.source}</a></p> : null}
            <p>{h.disclaimer}</p>
          </>
        ) : (
          <p>Press the glasses button. The published rule for where you are shows here, on the lenses and by voice before the photo is taken. Information only, not legal advice.</p>
        )}
      </main>
    </div>
  );
}
